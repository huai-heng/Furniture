"""API v1 路由聚合。

18 个模块 Router 按里程碑挂载（开发技术文档 2.3 / 4.2）：
- M1-03: auth, users, roles
- M1-04: navigation, content, products, leads, i18n
- M1-09: settings（只读）, members（基础）, inquiries/orders（只读）
- M2:    settings（写）, files, notifications, inquiries, orders, members, payments
- M3:    cases, jobs, search

约定：Router 仅做参数校验与响应封装（ok()），业务逻辑位于 Service 层。
"""

from fastapi import APIRouter

api_router = APIRouter()
