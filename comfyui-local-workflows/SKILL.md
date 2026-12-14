---
name: comfyui-local-workflows
description: Find, inspect, adapt, and run existing workflows on a local ComfyUI instance (including stock templates) without inventing a new node graph. Use when asked to generate or troubleshoot images, video, or audio with local ComfyUI. / 在本地 ComfyUI 中查找、检查、微调并运行现成工作流（含模板），不擅自新建节点图；适用于用户要求使用本地 ComfyUI 生成或排查图片、视频、音频的任务。
license: MIT
metadata:
  short-description: Local ComfyUI workflow runner / 本地 ComfyUI 工作流运行助手
---

# Local ComfyUI Workflows / 本地 ComfyUI 工作流

Use an existing workflow that fits the user's request. Preserve its graph and change only requested parameters unless the user explicitly asks for structural edits.

## Workflow

1. **Confirm the target is local.** Prefer the agent's ComfyUI integration or installed `comfy` CLI. Check its status and selected target before submitting anything. If the selected target is remote, do not silently use it for a local-only request. The bundled `scripts/check_local.py` is a read-only fallback for the default local endpoint `http://127.0.0.1:8188`; it only calls `GET /system_stats`.
2. **Find an existing fit.** Prefer the installed ComfyUI template gallery or the user's existing workflow files. Match the requested task, modality, references, aspect ratio, and output duration. If there is no compatible existing workflow, report the gap and ask whether the user wants to choose a different template or author/modify a graph; do not fabricate a graph and present it as an existing workflow.
3. **Inspect before running.** Read the workflow's notes and exposed parameter slots when available. Confirm the model and required custom nodes are already available, the inputs are the intended ones, and the workflow is actually local (not a hosted/partner API graph). Use the integration's live local compatibility check or validator when available. A cached gallery entry or successful file fetch alone does not prove the local install can run it.
4. **Make only scoped edits.** Change prompts, seeds, dimensions, reference inputs, or other exposed settings only as requested. Keep the original template intact; write a temporary/user-approved copy when editing a file. Do not install third-party node packs, download large models, or incur hosted/API charges without the user's explicit agreement.
5. **Run only when asked.** Before a heavy run, inspect available resources when the integration supports it. Do not silently lower requested resolution or quality to fit; explain the constraint and offer a trade-off. For long jobs, submit asynchronously and retain the job ID. On a timeout, check that job before resubmitting so a still-running job is not duplicated.
6. **Verify and deliver.** Poll the actual job status, fetch its outputs when supported, and verify the returned file paths. Report the selected workflow, meaningful parameter changes, job result, and output location. Never claim a render succeeded based only on a submitted job or a file that may still be downloading.

## ComfyUI-aware integrations

When these tools are available, use their equivalents in this order:

- Check the local server/target (`server_info`).
- Search existing local/free templates (`search_templates`, typically excluding API-tagged entries), then inspect the chosen one (`get_template`).
- Fetch it and require the live local compatibility check to report `runnable: true`; if the check is unavailable or false, validate/fix the missing local requirements before any run.
- Read workflow notes and slots before changing parameters. Prefer a stock template runner for an unchanged template; use a fetched, validated workflow when edits are needed.
- For long renders, use async submission and check the same job ID; retrieve verified outputs only after completion.

Tool names vary by agent. If an integration is absent, use the local ComfyUI UI/CLI/API that is actually installed; do not assume a tool exists just because it is named here.

## 中文操作要点

1. **确认本机目标。** 优先使用当前 agent 提供的 ComfyUI 集成或已安装的 `comfy` CLI；提交前先检查服务状态和目标地址。用户要求本地运行时，不得悄悄把任务发往远端。可用 `scripts/check_local.py` 只读检查默认本地地址 `http://127.0.0.1:8188`，它只请求 `GET /system_stats`。
2. **先找现成工作流。** 优先从已安装的 ComfyUI 模板库或用户现有工作流文件中选择，核对任务类型、图片/视频/音频模态、参考素材、宽高比和时长。如果没有兼容的现成工作流，说明缺口并询问用户是否换模板或允许新建/改造节点图；不得把自建图冒充现成工作流。
3. **检查后再运行。** 能读取时先查看模板说明和参数槽；确认模型、自定义节点已安装，输入素材正确，且工作流确实在本地执行而非调用托管/合作方 API。能用实时本地兼容性检查或验证器时必须使用。模板搜索结果或文件下载成功，不代表本机一定可运行。
4. **只做授权范围内的修改。** 仅按用户要求调整提示词、种子、尺寸、参考输入等参数。保留原模板；编辑文件时另存临时副本或用户指定副本。未经用户明确同意，不安装第三方节点包、不下载大型模型、不触发付费 API。
5. **用户要求运行后再提交任务。** 重任务运行前，在集成支持时检查可用资源。不要为了适配硬件而擅自降低用户要求的分辨率或画质；先说明限制并提供取舍。长任务异步提交并保存 job ID；超时先查询原任务，避免重复生成。
6. **核实后交付。** 查询真实任务状态，完成后再获取并核对输出路径。说明使用的工作流、重要参数变更、任务结果和文件位置。仅凭任务已提交或下载中的文件，不得宣称成片已完成。

若当前 agent 提供 ComfyUI 专用工具，可按其等价接口先查本地服务，再搜索并检查现成模板，通过实时本地兼容性验证后运行；长任务持续查询同一 job ID。工具名称随 agent 而异，不要假定不存在的集成一定可用。
