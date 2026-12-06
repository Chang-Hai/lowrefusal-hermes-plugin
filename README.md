# LowRefusal for Hermes Agent

The archive contains a native model-provider plugin for Hermes Agent 0.21.6 or later. It registers LowRefusal in the provider picker and uses Hermes's existing OpenAI Chat Completions transport and model discovery.

Download the plugin archive from the [LowRefusal guide](https://lowrefusal.com/docs/clients/hermes). Extract it into the active Hermes profile's plugin directory:

```sh
mkdir -p "${HERMES_HOME:-$HOME/.hermes}/plugins"
tar -xzf lowrefusal-hermes.tar.gz -C "${HERMES_HOME:-$HOME/.hermes}/plugins"
hermes model
```

In the provider picker, select **LowRefusal** and enter the key from your [API Keys dashboard](https://lowrefusal.com/dashboard/keys). You can also supply the key through the `LOWREFUSAL_API_KEY` environment variable before running Hermes.

To remove the integration, remove the extracted `model-providers/lowrefusal` directory from the active profile.
