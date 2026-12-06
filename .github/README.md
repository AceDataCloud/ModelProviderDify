<!-- Generated from README.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Ace Data Cloud for Dify

Use Ace Data Cloud chat, embedding and audio models in Dify. Add your API key under **Model Provider**, then select a model in an LLM node, Knowledge settings or the audio settings.

[Simplified Chinese](README_zh_Hans.md) · [Install from Marketplace](https://marketplace.dify.ai/plugin/acedatacloud/acedatacloud)

> **Run your first LLM workflow.** Install the plugin and configure your Ace API key. [Import the example workflow](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/v0.1.2/docs/quickstart.dify.yml) in Studio, select your credential, and choose **Test Run**. Choose GPT-4.1 mini and enter the example expenses. Its summary is in `summary_json`.

## 1. Install and authorize the provider

### Install from Dify Marketplace

Open [Ace Data Cloud](https://marketplace.dify.ai/plugin/acedatacloud/acedatacloud) in Dify Marketplace, select **Install**, and choose your workspace. The Marketplace package includes the GPT-4.1 mini preset and supports adding a custom chat model.

### Install a local package

If your workspace allows local packages, download the `.difypkg` from [GitHub Releases](https://github.com/AceDataCloud/ModelProviderDify/releases/latest). In Dify, choose **Plugins → Install Plugins → Local Package** and upload the file. This package includes the full catalog with 104 chat, 2 embedding, 2 text-to-speech and 2 speech-to-text presets.

### Configure the model provider

Open **Integrations → Model Provider → Ace Data Cloud** to configure your key.

1. Sign in at [Ace Data Cloud → Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen). Find **General Application**. If it is missing, select **Initialize General Application**.
2. If the **General Application** card has no key, select **Create API Key** first. Copy an authorized application API key, or choose **Manage Keys → Create** to make a separate key for this Dify workspace. Set expiry and API/usage restrictions as needed for a separate key. Do not use a platform management token.
3. In the provider's **Configure** dialog, paste the raw API token into the secret API-key field, without `Bearer` or quotes, and click **Save**. Saving reads `/v1/models` only; it never generates text or embeddings.

![Copy a key or open Manage Keys](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/get-api-key-en.png)

A general application key can access services your account is entitled to use; a service-specific key has narrower access. For restricted keys, permit `/v1/models` and the selected operation: `/v1/chat/completions`, `/v1/messages`, `/v1/embeddings`, `/v1/audio/speech` or `/v1/audio/transcriptions`. Confirm access and balance before running a workflow. If Save times out, inspect the existing credential before repeating it.

![Create a separate application key](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/create-api-key-en.png)

![Ace Data Cloud in the Dify model provider settings](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/44238d0b83a89583ba95beded66a620a39632e0f/_assets/tutorial/native-20261020/01-native-provider-configured.png)

## 2. Choose a model

- **Chat:** in an LLM node or **Default Models → System Reasoning Model**, select Ace Data Cloud and search for the desired model ID, such as `gpt-6.2-astra`, `gpt-6.2-sol`, a Claude or Gemini model. Selecting an item without running the workflow does not call the model.
- **Embeddings:** in Knowledge settings or the default embedding selector, choose an Ace Data Cloud embedding model. Saving credentials is read-only; indexing documents or running retrieval creates embedding API usage.
- **Speech:** choose `tts-1` or `tts-1-hd` and one of the published voices for text-to-speech; choose `whisper-1` or `gpt-transcribe` for audio transcription. Generating speech or transcribing an uploaded file creates API usage. Credential Save does not run either operation.
- **Chat with image input:** models whose public catalog declares vision expose Dify's image-input capability. `gpt-4o-image` is included because it is a published Chat Completions model. Image-only, audio and video generation APIs belong to their Dify tools, not the LLM selector.

The plugin chooses Chat Completions or Messages using each model's published endpoint bindings, not its name or vendor. A Messages-only model such as `claude-sonnet-5-5` uses `/v1/messages` with the Ace Bearer credential. The catalog does not publish context-window or tool-calling metadata. The plugin leaves unknown context windows and pricing unset, and does not guess tool support from model names. Maximum output defaults to 1,024 tokens as an editable request setting; it is not an advertised model limit. Keep values within the selected model's current documented limits.

For an explicitly configured model, **Add Model** remains available. Use the exact model ID and appropriate type. Existing custom context/output limits and feature settings take precedence, including a deliberate disabled image-input setting. Enable tool calling only for a model that supports it. There is no automatic replacement model or paid retry.

## 3. Create Start → LLM → Output

The example uses GPT-4.1 mini to summarize expenses as JSON. Running it uses your account’s current API pricing.

In **Studio**, click **Create → Create from Blank → Workflow**. Name it `Expense summary`. Add an **LLM** node and an **Output** node using **+**, and drag the connectors in this order:

**Start → LLM → Output**.

In **Start**, add a Paragraph input named `expenses` with label `Expenses JSON`, mark it required, and allow at least 2000 characters. In **LLM**, choose **Ace Data Cloud / gpt-4.1-mini**, Temperature `0`, Maximum tokens `400`. Keep failure retries off.

Use this system prompt:

```text
Return only a valid JSON object with keys currency, items, count and total.
Preserve each input name and numeric amount. Count the items and sum their amounts to two decimal places.
Do not add or omit any item. No markdown or extra text.
```

In the user prompt, type `Summarize these expenses:` and use the variable picker to insert **Start → expenses**. Do not paste the API key into a prompt.

![Select the model and input variable](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/03-configure.png)

In **Output**, add an output named `summary_json` and select **LLM → text** (String).

![Return the LLM text](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/05-output.png)

## 4. Run and compare the result

Click **Test Run**, paste this into **Expenses JSON**, then click **Start Run**:

```json
{"currency":"CNY","items":[{"name":"coffee","amount":12.5},{"name":"lunch","amount":28.75},{"name":"taxi","amount":8.75}]}
```

When the three nodes finish, `summary_json` should be valid JSON with the original items, `count: 3` and `total: 50.00`. This model node returns its completed text directly; do not add a media-task retrieval tool.

```json
{"currency":"CNY","items":[{"name":"coffee","amount":12.5},{"name":"lunch","amount":28.75},{"name":"taxi","amount":8.75}],"count":3,"total":50.00}
```

![Actual successful expense-summary run](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/06-result.png)

## Usage and costs

The plugin is free. Chat, embedding and audio API calls are billed at your account's current Ace Data Cloud prices. Dify may show a zero estimate because this plugin supplies no static price; **zero estimate does not mean free API usage**. The account usage ledger is authoritative. Per-request image-chat prices cannot be represented as token prices.

| Problem | Check |
|---|---|
| Only GPT-4.1 mini appears | Install the full-catalog author package or check for a Marketplace upgrade. |
| A model cannot be saved | Exact model ID and type, key expiry, service access and Allowed APIs. |
| 401/403 | Key permissions, content policy and balance. Never send the key in a support message. |
| 429 | Wait and reduce concurrency; this plugin does not retry automatically. |
| Timeout or server error | Check request history before resubmitting a billed request. |
| Embedding input is too long | Shorten or explicitly chunk your document; the plugin does not silently truncate input. |

Requests use the fixed `api.acedata.cloud` destination. See [Privacy](https://github.com/AceDataCloud/ModelProviderDify/blob/main/PRIVACY.md). [Issues](https://github.com/AceDataCloud/ModelProviderDify/issues) · dev@acedata.cloud
