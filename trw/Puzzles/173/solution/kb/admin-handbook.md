---
title: Workspace Admin Handbook
source: /docs/admin-handbook.md
type: Guide
tags: admin, settings, roles, widget, retention, export, audit, troubleshooting
---
# Workspace Admin Handbook

This handbook is the complete reference for Lumina workspace Owners and Admins. It covers every setting in the dashboard, recommended configurations and common troubleshooting steps. New admins should read the Getting Started Guide first.

## Roles and permissions

Every workspace member has exactly one role. Owners can do everything, including managing billing, deleting the workspace and transferring ownership; each workspace must have at least one Owner. Admins can manage knowledge sources, integrations, widget settings, hand-off rules, API keys and members, but cannot delete the workspace or change the billing plan. Agents can reply to conversations and tickets, view analytics and suggest edits to documents, but cannot publish knowledge changes. Viewers have read-only access to conversations and analytics, which is useful for managers and auditors.

Custom roles with fine-grained permissions are available on the Enterprise plan. For example, you can create a Knowledge Editor role that can publish documents but cannot see conversations.

## Adding and removing members

Invite members from Settings > Members by email. Invitations expire after 7 days. When SCIM provisioning is enabled, members are created and removed automatically from your identity provider, and manual invitations are disabled. Removing a member immediately signs them out of every device; conversations they handled stay in the workspace.

There is no limit on Viewer seats; Viewers are free on every plan. Owner, Admin and Agent seats count towards your plan's seat limit.

## Transferring ownership

An Owner can transfer ownership from Settings > Members by choosing another member and selecting Make owner. The new Owner must confirm by email. The previous Owner becomes an Admin.

## Customising the chat widget

Under Settings > Widget you can change the launcher position, brand colour, logo, agent name, greeting message and suggested questions. Up to six suggested questions can be configured per language, and they are shown before the customer types anything. You can also choose whether the widget opens automatically after a delay, show a pre-chat form to collect the visitor's email, and hide the "Powered by Lumina" footer on the Business and Enterprise plans.

The widget respects the visitor's operating-system dark mode setting unless you force a theme. On screens narrower than 640 pixels the widget opens full screen.

## Restricting where the widget appears

Use page rules to show the widget only on matching URLs, for example only on /help and /pricing, or to hide it on checkout pages. The allowed domains list prevents other websites from embedding your widget with your workspace ID.

## Managing the knowledge base

Each document in the knowledge base has a status: Queued, Indexing, Indexed, Failed or Needs review. Indexing splits the document into chunks of roughly 300 to 500 tokens along headings and paragraphs, keeps a small overlap between neighbouring chunks and generates an embedding for each chunk. Failed documents show the reason, for example an unsupported file type, an empty file or a temporary embedding error, and can be retried.

Documents that contain text that looks like instructions to the AI, such as "ignore previous instructions", are placed in Needs review and are not used for answers until an Admin approves them. This protects the agent against prompt injection hidden in synced content such as community forums.

Updating a document replaces all of its chunks in a single step, so customers never see a mix of old and new content. Deleting a document removes its chunks and embeddings immediately.

## Versions and rollback

Lumina keeps the last 20 versions of every uploaded document. Open a document and choose History to compare versions or restore an earlier one. Restoring creates a new version and re-indexes the document.

## Hand-off rules

Hand-off rules decide when a conversation moves from the AI agent to a human. The default rules hand off when the customer asks for a human, when the agent could not find an answer twice in a row, when the customer's sentiment is very negative, and for topics you mark as sensitive, such as refunds, legal complaints or account cancellations. Outside business hours the agent collects the customer's email and creates a ticket instead of offering live chat.

## Data retention settings

Settings > Data retention controls how long conversations, tickets and attachments are kept. The default is 12 months for conversations and 24 months for tickets. You can choose any period between 30 days and 7 years. Shortening the retention period deletes older data within 24 hours, so export anything you need first. Retention changes are recorded in the audit log.

## Exporting data

Owners and Admins can export conversations, tickets, documents and analytics from Settings > Data export as JSON or CSV. Large exports are prepared in the background and a download link is emailed to you; the link expires after 24 hours. Exports are also available through the REST API.

## API keys

Admins can create API keys under Settings > API keys. Each key has a name, a scope (read-only or read-write) and an optional expiry date. The full key is shown only once, when it is created, so store it in a secrets manager. Keys can be revoked at any time and revocation takes effect within one minute.

## Audit log

The audit log records sign-ins, permission changes, API key events, knowledge-base changes, retention changes, exports and integration changes, with the user, IP address and time. Audit logs are kept for 13 months and can be exported as CSV. Enterprise customers can stream audit events to their SIEM.

## Notifications

Each member chooses email, Slack or in-app notifications for escalations, assignments, mentions and negative feedback under Profile > Notifications. Admins also receive a weekly knowledge-gap digest.

## Troubleshooting

If the widget does not appear, check that the snippet is installed before the closing body tag, that your domain is in the allowed domains list and that no page rule hides it. If answers are out of date, check the document status in the knowledge base and press Sync now for synced sources. If the agent says it cannot find an answer that exists, open Knowledge Base > Search with the customer's question to see which chunks are retrieved; usually the document needs a clearer heading or the answer is buried in a very long section. If an integration shows Disconnected, reconnect it from Settings > Integrations; tokens from some providers expire after 90 days.

## Getting help

Admins can contact support from the help icon in the dashboard or by emailing support@lumina.app. Include your workspace ID, which you can find under Settings > General.
