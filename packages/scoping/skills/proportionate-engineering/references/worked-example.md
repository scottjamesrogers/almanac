# Worked example: a credential store on the way to drafting email

## What happened

- **Outcome wanted:** an agent drafts email replies.
- **Chain as built:** drafts need the mail provider's API → the API needs a credential → the credential needs secure storage → build a small CLI wrapper over the operating system's credential store → the store's current APIs want a signed application → research into code signing and entitlements.
- **Result:** the session was spent on the fourth link. No email was drafted.

Each step was reasonable on its own. Together, the prerequisites consumed the outcome.

## The proportionate version

1. **Outcome and chain**, written first: drafts ← mail API access ← a token with mail scopes ← somewhere to keep a secret.
2. **Riskiest link:** getting a token with mail scopes at all. That often depends on registering an app and an administrator's consent, which is a question for whoever runs the account, not code. Check it first. If it cannot be done, nothing downstream matters, and the outcome needs a different route.
3. **Cheapest unblock for storage:** the operating system's credential store already has a command-line tool. A tool that needs the secret calls it, or reads an environment variable populated from it. No wrapper, no signing: that is the whole credential layer at tier 1.
4. **Fallback if the token link is blocked:** a tier 0 route to the same outcome. For example, the agent writes the draft text and the user pastes it into their mail client. It is crude, but it delivers the outcome today while the proper route waits on an approval.
5. **Harden later, only if it hurts:** a proper credential CLI becomes worth building only if several tools need secrets, the calls become repetitive, or the tool moves to another platform.

## The general lesson

When a link's cheapest solution is "research the platform's preferred API", first look for the platform's existing command-line tool, then for a cruder route to the outcome, and only then ask the user whether the research is worth it.
