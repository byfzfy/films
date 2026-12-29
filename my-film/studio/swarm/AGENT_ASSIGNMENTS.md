# Who owns which files. Nobody writes outside the own list.
| Role | Does | Owns |
|---|---|---|
| Lead (main session) | architecture, local engine, form compiler, provider manager, card lock, website, benchmark of language models, integration | studio/local/*.mjs, studio/local/forms/**, studio/web/**, studio/swarm/** |
| Senses (agent) | local eyes and ears, replaces every Gemini review | studio/local/senses/** |
| Knowledge (agent) | knowledge base with search, internet research without AI services | studio/local/know/**, studio/local/web/** |
| Reviewer (agent, later) | attacks the finished system, changes nothing | studio/swarm/REVIEW.md |
Fewer agents than the order names, on purpose: the Pro plan has a 5-hour limit, and the 18 roles are covered by these four one after the other.
