# Telegram Media Downloader 服务器改造说明（新增 /download_list）

本文用于让运维助手在服务器上快速完成改造并验证。

## 目标

在不影响原有 `/download` 逻辑的前提下，新增机器人命令 `/download_list`，支持一次下发多个离散消息 ID/区间。

- 旧命令：`/download`（保持不变）
- 新命令：`/download_list`

---

## 一、改造文件清单

需要确保服务器代码包含以下变更：

1. `module/bot.py`
   - 注册新命令 `download_list`
   - 注册新消息处理函数 `download_list_from_bot`
   - 帮助文案中加入 `/download_list`
   - 从新模块导入解析函数：
     - `from module.download_list_parser import parse_download_list_ranges`

2. `module/download_list_parser.py`（新增文件）
   - 提供函数 `parse_download_list_ranges(ranges_str: str)`

3. `module/language.py`
   - 增加多语言词条：
     - `Download non-consecutive messages in one command`
     - `Range syntax is supported in download_list`
     - `Invalid download_list id/range format`
     - `Received download_list task`
     - `segments`

4. `README_CN.md`
   - 增补 `/download_list` 使用说明（可选，但建议）

5. `tests/module/test_bot.py`（新增文件）
   - 对 `parse_download_list_ranges` 做解析单测

---

## 二、功能说明

### 新命令格式

```text
/download_list <chat_link> <id_or_range_list> [filter]
```

### 参数解释

- `chat_link`：任意该群消息链接（如 `https://t.me/c/2672877154/7868`）
- `id_or_range_list`：逗号分隔，支持：
  - 单条 ID：`1359`
  - 区间：`7888-7897`
  - 混合：`1359,1354,1221,7888-7897`
- `[filter]`：可选，语法与旧 `/download` 一致

### 示例

```text
/download_list https://t.me/c/2672877154/7868 1359,1354,1221
/download_list https://t.me/c/2672877154/7868 7868,7878,7888-7897,9556-9559
/download_list https://t.me/c/2672877154/7868 1359,1354,1221 media_type == "video"
```

---

## 三、运维落地步骤（建议）

> 以下步骤适用于已部署该项目的 Linux 服务器。

1. 备份当前代码目录
2. 拉取/同步最新改造代码
3. 安装依赖（如已有可跳过）
4. 重启服务（systemd/docker-compose/supervisor 按现网方式）
5. 用机器人命令做回归测试

### 最小回归检查

1. 旧命令回归

```text
/download https://t.me/c/2672877154/7868 7868 7868
```

预期：行为与改造前一致。

2. 新命令离散 ID

```text
/download_list https://t.me/c/2672877154/7868 1359,1354,1221
```

预期：机器人提示收到任务并创建多段下载任务。

3. 新命令区间混合

```text
/download_list https://t.me/c/2672877154/7868 7888-7897,9556-9559
```

预期：两段区间均进入下载流程。

4. 错误输入

```text
/download_list https://t.me/c/2672877154/7868 100-90
```

预期：提示格式错误。

---

## 四、常见问题

1. **机器人没响应 `/download_list`**
   - 检查 `module/bot.py` 是否已注册命令与 handler。
   - 确保服务已重启并加载新代码。

2. **提示翻译 key 原样输出**
   - 检查 `module/language.py` 是否包含新增词条。

3. **解析函数找不到**
   - 检查是否新增了 `module/download_list_parser.py`。
   - 检查 `module/bot.py` 导入路径是否正确。

4. **依赖报错（pyrogram/loguru）**
   - 执行 `pip install -r requirements.txt`。

---

## 五、改造边界说明

- 本次改造 **不修改** 旧的 `/download` 参数解析与逻辑。
- `/download_list` 是独立命令，属于“加法改造”。
- 任务执行依旧复用既有下载流程（TaskNode + download_chat_task），风险面较小。
