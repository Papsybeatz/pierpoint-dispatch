const express = require('express');
const Stripe = require('stripe');
const config = require('../config');
const airtable = require('../airtable');
const { logEvent } = require('../events');

const router = express.Router();
const idOf = (value) => (typeof value === 'string' ? value : value?.id);

async function findPro(formula) {
  const [pro] = await airtable.list('Pros', formula);
  return pro;
}

async function findByStripeIds(subscriptionId, customerId) {
  const bySub = subscriptionId && await findPro(`{stripe_subscription_id}=${airtable.quote(subscriptionId)}`);
  return bySub || (customerId ? findPro(`{stripe_customer_id}=${airtable.quote(customerId)}`) : undefined);
}

// Stripe event -> Events.event_type option.
const EVENT_TYPES = {
  'checkout.session.completed': 'subscription_checkout_completed',
  'customer.subscription.created': 'subscription_updated',
  'customer.subscription.updated': 'subscription_updated',
  'customer.subscription.deleted': 'subscription_deleted',
  'invoice.payment_failed': 'invoice_payment_failed',
  'payment_intent.succeeded': 'payment_intent_succeeded',
};
// Pros.subscription_status options.
const SUBSCRIPTION_STATUSES = ['trialing', 'active', 'past_due', 'canceled', 'unpaid', 'incomplete', 'paused'];
const updatePro = (id, fields) => airtable.update('Pros', id, { ...fields, updated_at: new Date().toISOString() });

// Returns the Pro the event applies to, if one was found.
async function apply(event) {
  const object = event.data.object;
  switch (event.type) {
    case 'checkout.session.completed': {
      const email = object.customer_details?.email || object.customer_email;
      const pro = email && await findPro(`LOWER({email})=${airtable.quote(email.toLowerCase())}`);
      if (pro) {
        await updatePro(pro.id, {
          status: 'active',
          stripe_customer_id: idOf(object.customer),
          stripe_subscription_id: idOf(object.subscription),
        });
      } else {
        console.warn(`Stripe ${event.id}: no Pro matches the checkout email`);
      }
      return pro;
    }
    case 'customer.subscription.created':
    case 'customer.subscription.updated':
    case 'customer.subscription.deleted': {
      const pro = await findByStripeIds(object.id, idOf(object.customer));
      if (!pro) {
        console.warn(`Stripe ${event.id}: no Pro matches this subscription`);
        return;
      }
      let status = ['active', 'trialing'].includes(object.status) ? 'active' : 'paused';
      if (event.type === 'customer.subscription.deleted' || object.status === 'canceled') status = 'cancelled';
      const subscription = object.status === 'incomplete_expired' ? 'canceled' : object.status;
      await updatePro(pro.id, {
        status,
        subscription_status: SUBSCRIPTION_STATUSES.includes(subscription) ? subscription : undefined,
      });
      return pro;
    }
    case 'invoice.payment_failed': {
      console.warn(`Stripe ${event.id}: invoice payment failed for customer ${idOf(object.customer)}`);
      return findByStripeIds(undefined, idOf(object.customer));
    }
    default:
      return undefined;
  }
}

router.post('/', express.raw({ type: '*/*', limit: '10mb' }), async (req, res) => {
  if (!config.stripe.webhookSecret) {
    console.error('STRIPE_WEBHOOK_SECRET is missing');
    return res.status(503).json({ ok: false, error: 'Webhook is not configured' });
  }
  let event;
  try {
    event = Stripe.webhooks.constructEvent(req.body, req.get('stripe-signature'), config.stripe.webhookSecret);
  } catch {
    return res.status(400).json({ ok: false, error: 'Invalid signature' });
  }

  // Stripe redelivers events. A recorded idempotency_key has already been applied.
  const seen = await airtable.list('Events', `{idempotency_key}=${airtable.quote(event.id)}`);
  if (seen.length) return res.json({ received: true, duplicate: true });

  // Errors reach the 500 handler, so Stripe retries the delivery.
  const pro = await apply(event);
  await logEvent({
    type: EVENT_TYPES[event.type],
    key: event.id,
    actor: 'stripe',
    pro: pro?.id,
    payload: { stripe_type: event.type, object: event.data.object },
  });
  res.json({ received: true });
});

module.exports = router;
