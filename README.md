# ComfyUI Local Workflows / 本地 ComfyUI 工作流助手

A bilingual Agent Skill for finding, checking, and running **existing workflows on a local ComfyUI instance**. It favors stock templates, validates local compatibility, preserves the workflow graph, and verifies completed outputs.

本项目是一个中英双语 Agent Skill：帮助 agent 在**本地 ComfyUI** 中查找、检查并运行现成工作流。默认优先使用现成模板、先验证本机兼容性、不擅自重建节点图，并在交付前核实生成结果。

## One-command install / 一键安装

After this repository is published, replace `YOUR_GITHUB_NAME/REPOSITORY` with its GitHub owner/repository:

```bash
npx skills add YOUR_GITHUB_NAME/REPOSITORY --skill comfyui-local-workflows -a codex -g -y
```

For another supported agent, replace `codex` with its identifier, or omit `-a codex -g` to let the installer offer its normal target selection. The installer accepts GitHub repository sources, a selected skill name, and agent/global-scope options. See the [Skills CLI documentation](https://www.skills.sh/docs) and [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

仓库发布后，将命令中的 `YOUR_GITHUB_NAME/REPOSITORY` 替换为 GitHub 用户名和仓库名即可：

```bash
npx skills add YOUR_GITHUB_NAME/REPOSITORY --skill comfyui-local-workflows -a codex -g -y
```

安装到其他受支持的 agent 时，将 `codex` 替换为对应标识；也可省略 `-a codex -g`，使用安装器交互选择。该安装方式会从 GitHub 仓库中选择指定 skill，并安装到 Codex 的全局技能目录。

## Included / 文件内容

- `comfyui-local-workflows/SKILL.md` — bilingual workflow guidance in the portable Agent Skills format.
- `comfyui-local-workflows/agents/openai.yaml` — optional Codex UI metadata.
- `comfyui-local-workflows/scripts/check_local.py` — dependency-free, read-only check of `http://127.0.0.1:8188/system_stats`.

## Local test / 本地验证

```bash
python comfyui-local-workflows/scripts/check_local.py
```

Use `--url http://127.0.0.1:PORT` for a different local port. The helper only accepts localhost/loopback HTTP URLs, makes a single `GET /system_stats` request, and omits the server's command line from output.

用 `--url http://127.0.0.1:端口` 指定其他本地端口。此脚本仅接受 localhost/回环地址，只发出一次 `GET /system_stats` 请求，不会输出服务启动命令行。

## Format references / 格式参考

- [Agent Skills specification](https://agentskills.io/specification)
- [Skills CLI](https://github.com/vercel-labs/skills)

## License / 许可

MIT — see [`LICENSE`](LICENSE).
