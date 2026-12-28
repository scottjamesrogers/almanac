# Glossary Map

## Contexts

- [almanac](./GLOSSARY.md): how packages are built, released and provisioned, and anything that applies to more than one package. Its decisions are in [docs/adr/](./docs/adr/).
- [software-development](./packages/software-development/GLOSSARY.md): what the `software-development` skills make an agent do, from aligning an issue to landing its change. Its decisions are in [packages/software-development/docs/adr/](./packages/software-development/docs/adr/).

A decision or term that concerns one package goes in that package's context, and one that concerns more than one goes in almanac's. Another package gets a context, with its own `GLOSSARY.md` and `docs/adr/`, when it first has a decision or term of its own.

## Relationships

- **almanac → software-development**: almanac's decisions bind every package, `software-development` included, such as how it is released (ADR 0002) and how its skills relate to upstream (ADR 0005). `software-development`'s decisions cover only what its own skills make an agent do.
