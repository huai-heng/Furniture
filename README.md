# 栖木 QIMU · 企业家居官网与后台管理系统（QIMU-WEB）

FastAPI + React 的企业官网（前台 F-01～F-21）与后台管理系统（A-01～A-10），含 B 端电商订货闭环与 7 国语言。

> 文档基线位于 `../更新版/`（只读引用）：
> - `企业家居网站_PRD文档.md`（v1.6）— 需求与验收标准
> - `栖木家居官网_UIUX设计规范文档.md`（v1.5）— 视觉、组件、无障碍与走查清单
> - `栖木家居网站_开发技术文档.md`（v1.5）— 架构、18 模块、API 契约、开发规范
> - `栖木家居网站_数据库设计文档.md`（v1.6）— 31 表 DDL、种子 SQL、索引、迁移规则
> - `栖木家居网站_项目开发实施方案.md`（v1.1）— 里程碑、排期与决策基线
> - `栖木家居网站_M1迭代任务清单.md` — M1 任务单与 OpenAPI 契约草案

## 目录结构

```
qimu-web/
├── backend/            # FastAPI + SQLAlchemy 2.0(async) + Alembic + Celery
├── frontend/
│   ├── apps/web        # 前台官网 React 18 + Vite + TypeScript + Tailwind（SSG）
│   ├── apps/admin      # 后台管理 React 18 + Vite + TypeScript + Ant Design Pro（纯 SPA）
│   └── packages/       # tokens（设计令牌） / api-client（OpenAPI 生成） / ui-shared
├── deploy/nginx/       # Nginx 入口配置（静态、/api 反代、/admin SPA 回退）
├── docker-compose.yml  # 9 服务：nginx / frontend / api / worker / beat / postgres / redis / elasticsearch / minio
├── .env.example        # 环境变量样例（禁止提交真实密钥）
└── .gitlab-ci.yml      # CI：lint → test → migrate → build
```

## 快速开始（本地）

```bash
cp .env.example .env
docker compose up -d --build
# 前台占位页 http://localhost/
# 后台占位页 http://localhost/admin/
# API 健康检查 http://localhost/api/v1/ 由 Nginx 转发到 api:8000；直连 http://localhost:8000/health（如开放端口）
```

> 说明：api 容器启动时执行 `alembic upgrade head` 再启动 uvicorn（本地/测试便捷方式）；生产发布按技术文档 12.1 由发布流程单独执行迁移，先 worker 后 api 灰度切流。

## 后端本地开发（不使用 Docker 时）

```bash
cd backend
python -m venv .venv && source .venv/Scripts/activate   # Windows Git Bash；PowerShell 用 .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest -q
ruff check app tests
uvicorn app.main:app --reload --port 8000
```

## 前端本地开发

```bash
cd frontend
npm install
npm run dev:web     # http://localhost:5173
npm run dev:admin   # http://localhost:5174/admin/
```

## 里程碑状态

| 里程碑 | 范围 | 状态 |
|--------|------|------|
| M1-01 | 脚手架、Docker Compose、CI、环境变量 | 已完成（2026-12-22） |
| M1-02 | ORM 模型（31 表）+ `0001_init_schema` + `0002_seed_base` | 待开始 |
| M1-03～M1-09 | 见《M1 迭代任务清单》 | 待开始 |
| M2～M4 | 电商与后台 / 增强 / 观测 | 待开始 |

## 纪律

- 所有密钥经环境变量注入，禁止入库；`.env` 已被 `.gitignore` 忽略。
- 接口契约以 `/openapi.json` 为唯一契约源，`packages/api-client` 由生成而来，禁止手写接口类型。
- 金额以「分」存 `BIGINT`；时间以 UTC 存储、ISO 8601 输出；语言码为 BCP 47（默认 `zh-CN`）。
