# Cloud Training Artifacts

公开的软件制品分发仓库。只发布获准公开的代码、运行包、合成测试数据和校验清单。

## 文件大小规则

| 分类 | 存放位置 | 管理上限 |
| --- | --- | --- |
| 代码、文档、JSON/CSV 清单 | main 分支 | 单文件 10 MiB（项目规则） |
| ZIP、模型、较大的公开结果 | GitHub Releases | 每个分卷建议不超过 1 GiB，必须小于 2 GiB |

GitHub 普通 Git 单文件上限 100 MiB；Release 单个版本最多 1,000 个附件。不要将大文件反复提交进 Git 历史，也不要把 GitHub 当作无限制备份盘。

## 发布与下载

1. 每次发布使用唯一版本标签，如 `project-v1.2.0`。大包以编号分卷，文件名包含版本及分包 ID。
2. 每个 Release 附 `manifest.json` 或 `SHA256SUMS`，记录文件名、实际字节数、SHA-256、任务 ID、版本和范围。
3. 工作节点只使用指定版本的真实下载链接，先核对文件字节数、SHA-256，再按明确授权使用；失败则报告，不盲目重试。
4. 断点与完整结果按任务 ID 和代次分开，不能重复统计；每次更新建立新版本，不悄悄替换旧资产。
5. 定期核对总文件数、总字节数和重复校验值。删除历史资产前先确认已另行备份和不再依赖。

## 公开边界

此仓库及 Release 任何人均可下载。禁止上传访问令牌、密码、个人数据、未授权第三方素材或其他不能公开的项目文件。先确认权利和公开许可，再发布数据；私有结果另存。

GitHub 官方规则：[大文件](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Release 限制](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
