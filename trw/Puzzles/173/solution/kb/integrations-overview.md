---
title: Integrations Overview
source: /docs/integrations.md
type: Guide
tags: integrations, zendesk, slack, salesforce, api, webhooks
---
# Integrations Overview

Lumina connects to the tools your support team already uses. Integrations are configured under Settings > Integrations and most take less than five minutes to connect.

## Help desks

Lumina integrates natively with Zendesk, Intercom, Freshdesk, HubSpot Service Hub and Gorgias. The agent can answer tickets inside your help desk, add internal notes with suggested replies, tag and route tickets, and hand conversations to a human agent with the full transcript attached.

## Messaging channels

The AI agent can answer customers on your website chat widget, email, WhatsApp Business, Facebook Messenger, Instagram direct messages, Slack Connect and Microsoft Teams. Voice channels are not supported yet.

## Knowledge sources

You can sync knowledge from Zendesk Guide, Intercom Articles, Notion, Confluence, Google Drive, SharePoint, GitHub repositories and public websites. Synced sources are re-indexed automatically every 24 hours, or immediately when you press Sync now.

## CRM and e-commerce

Salesforce and HubSpot CRM integrations let the agent look up the customer's account, plan and open opportunities. Shopify and WooCommerce integrations let the agent check order status, tracking links and return eligibility. These actions are read-only unless an admin explicitly enables write actions.

## Slack notifications

The Slack app posts alerts to a channel when a conversation is escalated, when a customer leaves negative feedback, or when the agent could not answer a question. You can reply from Slack and the response is sent back to the customer.

## REST API and webhooks

The Lumina REST API lets you send messages, manage documents and read analytics. API keys are created by Admins under Settings > API keys. The API is rate limited to 600 requests per minute per workspace on Business and 3,000 on Enterprise; Starter workspaces get 60 requests per minute. Webhooks are signed with HMAC-SHA256 and retried with exponential backoff for up to 24 hours.

## Zapier and Make

For tools without a native integration, Lumina has apps for Zapier and Make with triggers for new conversations, escalations and feedback.
