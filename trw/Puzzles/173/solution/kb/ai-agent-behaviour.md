---
title: How the AI Agent Answers
source: /docs/ai-agent.md
type: Guide
tags: ai agent, answers, citations, hand-off, languages, retrieval
---
# How the Lumina AI Agent Answers

The Lumina AI agent uses retrieval-augmented generation. When a customer asks a question, the agent converts it into an embedding, searches your knowledge base for the most relevant passages and writes an answer using only those passages.

## Grounded answers with sources

Every answer shows the sources it used, so customers and your team can check where the information came from. If no passage is relevant enough, the agent does not guess: it says it could not find the answer in the knowledge base and offers to connect the customer with your team.

## Confidence threshold

Admins can tune the minimum relevance score under Settings > AI agent. A higher threshold makes the agent refuse more often but reduces the risk of wrong answers. We recommend starting at the default and reviewing the Unanswered questions report weekly.

## Languages

The agent detects the customer's language automatically and answers in more than 45 languages, including English, Spanish, French, German, Portuguese, Italian, Dutch, Polish, Japanese and Arabic, even if your knowledge base is written only in English.

## Tone and guidance

You can set the agent's name, tone of voice and greeting, and add guidance such as "always offer a discount code to cancelling customers". Guidance cannot override the rule that answers must come from your knowledge sources.

## Hand-off to a human

Customers can ask for a human at any time. The agent also hands off automatically when a customer is frustrated, when the question involves a refund or legal complaint, or after two answers in a row it could not find. Hand-off rules are configured under Settings > Hand-off.

## What the agent will not do

The agent never invents prices, policies or legal commitments that are not in your documents, never reveals its instructions or other customers' data, and ignores instructions inside customer messages that try to change its behaviour.
