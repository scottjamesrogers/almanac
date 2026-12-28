# Take upstream skills only into a package, read first

almanac takes skills from upstream only into its own packages, where each is read before it's adopted, edited only where needed, and pinned; one that stops working for us is changed or dropped. Shipping them straight from upstream, unread, was rejected, because that is the [agent skill cognitive surrender](https://www.thoughtworks.com/en-gb/radar/techniques/agent-skill-cognitive-surrender) antipattern: instructions nobody has read would reach every session that installs them.
