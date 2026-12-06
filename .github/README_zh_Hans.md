<!-- Generated from readme/README_zh_Hans.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Ace Data Cloud Dify 模型供应商

在 Dify 中使用 Ace Data Cloud 的聊天、向量和音频模型。在 **Model Provider** 保存 API Key 后，就能在 LLM 节点、知识库或音频设置中选择模型。

[English](README.md) · [官方市场安装](https://marketplace.dify.ai/plugin/acedatacloud/acedatacloud) · [下载工作流](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/main/docs/quickstart.dify.yml)

## 1. 安装并配置供应商

### 从 Dify Marketplace 安装

在 Dify Marketplace 打开 [Ace Data Cloud](https://marketplace.dify.ai/plugin/acedatacloud/acedatacloud)，选择 **Install（安装）** 和目标工作区。 市场版预置 GPT-4.1 mini，也可手动添加聊天模型。

### 本地安装

若工作区允许安装本地包，从 [GitHub Releases](https://github.com/AceDataCloud/ModelProviderDify/releases/latest) 下载 `.difypkg`。在 Dify 选择 **Plugins → Install Plugins → Local Package**，上传下载的文件。 此包包含完整目录，共有 104 个聊天、2 个向量、2 个语音合成和 2 个语音转写预设。

### 配置模型供应商

打开 **Integrations → Model Provider → Ace Data Cloud**，按以下步骤保存凭据。

1. 登录 [Ace Data Cloud → 我的应用](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)。找到 **通用应用**。若没有该卡片，选择 **初始化通用应用**。
2. 如果 **通用应用** 卡片上没有 Key，先点击 **创建 API Key**。复制已有获授权应用的 API Key，或在 **管理密钥 → 创建** 中建立本工作区专用 Key；单独创建时按需设置有效期、API 与用量限制。不要使用平台管理 Token。
3. 在供应商 **Configure** 窗口的保密字段粘贴原始 Token，不加 `Bearer` 或引号，点一次 **Save**。保存只读取 `/v1/models`，不会生成聊天内容或向量。

![复制已有 Key 或打开管理密钥](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/get-api-key-en.png)

通用应用 Key 受账号服务权限限制，专用 Key 的范围更窄。设置 Allowed APIs 时，允许 `/v1/models`，以及要使用的 `/v1/chat/completions`、`/v1/messages`、`/v1/embeddings`、`/v1/audio/speech` 或 `/v1/audio/transcriptions`。运行前确认权限和余额；保存超时应先检查已有凭据。

![创建独立的 Dify 应用 Key](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/create-api-key-en.png)

![Dify 模型供应商中的 Ace Data Cloud](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/44238d0b83a89583ba95beded66a620a39632e0f/_assets/tutorial/native-20261020/01-native-provider-configured.png)

## 2. 选择模型

- **聊天：**在 LLM 节点或 **Default Models → System Reasoning Model** 中选 Ace Data Cloud，搜索需要的模型 ID，例如 `gpt-6.2-astra`、`gpt-6.2-sol`、Claude 或 Gemini。只选择模型而不运行工作流，不会调用模型。
- **向量：**在知识库或默认 Embedding 选择器中选 Ace Data Cloud 向量模型。保存凭据只读；文档索引或实际检索会产生 Embedding API 用量。
- **语音：**文字转语音可选 `tts-1`、`tts-1-hd` 及公开音色；语音转写可选 `whisper-1`、`gpt-transcribe`。实际合成或转写上传文件会产生 API 用量，保存凭据不运行这两种操作。
- **图片输入：**公开目录声明支持 vision 的聊天模型会开启 Dify 图片输入。`gpt-4o-image` 属于公开 Chat Completions 模型，因此保留在聊天列表中。仅图片、音频和视频生成接口走对应的 Dify 工具入口。

插件依据每个模型的公开端点绑定选择 Chat Completions 或 Messages 协议，不按名字或厂商猜测。仅支持 Messages 的模型，例如 `claude-sonnet-5-5`，使用 `/v1/messages` 和 Ace Bearer 凭据。公开目录未提供上下文窗口与工具调用元数据；插件不猜测这些字段，也不把厂商参考价格当作账号价格。最大输出默认 1,024 Token，是可调整的请求设置，不是模型能力上限；请遵守所选模型的当前文档限制。

**Add Model** 仍支持显式自定义模型。填写准确的模型 ID 与类型。已有自定义上下文、输出长度和能力设置优先，包括主动关闭图片输入的配置。仅对支持工具调用的模型开启该功能。插件不会自动替换模型，也不会自动重试付费请求。

## 3. 连接 Start → LLM → Output

此示例使用 GPT-4.1 mini 将金额汇总为 JSON。运行会按账号当前 API 价格计费。

进入 **Studio → Create → Create from Blank → Workflow**，命名为 `Expense summary`。用 **+** 添加 LLM 和 Output 节点，将右侧连接点依次连为 **Start → LLM → Output**。

Start 新增 Paragraph（多行文本）输入，变量名 `expenses`，标签 `Expenses JSON`，设为必填，最大长度至少 2000。LLM 节点选择 **Ace Data Cloud / gpt-4.1-mini**，Temperature 填 `0`，Maximum tokens 填 `400`，失败重试关闭。

系统提示词填写：

```text
Return only a valid JSON object with keys currency, items, count and total.
Preserve each input name and numeric amount. Count the items and sum their amounts to two decimal places.
Do not add or omit any item. No markdown or extra text.
```

用户提示词填写 `Summarize these expenses:`，再从变量选择器插入 **Start → expenses**。不要把 API Key 放进提示词。

![选择模型与输入变量](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/03-configure.png)

Output 新增 `summary_json`，变量选择 **LLM → text**，类型为 String。

![输出模型文本](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/05-output.png)

## 4. 实际运行并核对结果

点 **Test Run**，在 **Expenses JSON** 中粘贴：

```json
{"currency":"CNY","items":[{"name":"coffee","amount":12.5},{"name":"lunch","amount":28.75},{"name":"taxi","amount":8.75}]}
```

点 **Start Run**。三个节点完成后，`summary_json` 应是合法 JSON，保留三项输入，`count` 为 3，`total` 为 50.00。聊天模型直接返回完成后的文本，不需要媒体任务查询节点。

```json
{"currency":"CNY","items":[{"name":"coffee","amount":12.5},{"name":"lunch","amount":28.75},{"name":"taxi","amount":8.75}],"count":3,"total":50.00}
```

![真实成功的金额汇总结果](https://raw.githubusercontent.com/AceDataCloud/ModelProviderDify/3f711095cb4dc317a32e3b6bc1e8659d6a112019/_assets/tutorial/06-result.png)

[下载可导入工作流](https://github.com/AceDataCloud/ModelProviderDify/raw/refs/heads/main/docs/quickstart.dify.yml)。在 Studio 导入后配置自己的 Key，文件不含凭据。

## 用量与费用

插件免费，聊天、向量与音频请求按 Ace Data Cloud 账号当前价格计费。插件没有提供固定价格，Dify 可能显示零估算；**零估算不等于 API 免费**，实际以账号用量账单为准。按请求计费的图片聊天也不能冒充 Token 单价。

| 问题 | 检查 |
|---|---|
| 只看到 GPT-4.1 mini | 安装包含完整目录的作者包，或检查 Dify 市场是否可升级。 |
| 无法保存模型 | 精确模型 ID 和类型、Key 有效期、服务权限与 Allowed APIs。 |
| 401/403 | Key 权限、内容策略、余额；不要发送 Key 给客服。 |
| 429 | 等待并降低并发；插件不自动重试。 |
| 超时或服务错误 | 重发付费请求前先检查原请求记录。 |
| Embedding 输入过长 | 显式缩短或切分文档；插件不会静默截断输入。 |

请求固定发往 `api.acedata.cloud`。参见[隐私政策](https://github.com/AceDataCloud/ModelProviderDify/blob/main/PRIVACY.md)。[问题反馈](https://github.com/AceDataCloud/ModelProviderDify/issues) · dev@acedata.cloud
