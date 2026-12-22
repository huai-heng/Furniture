FROM node:22-alpine AS build

WORKDIR /src
COPY . .
RUN npm install --no-audit --no-fund && npm run build

FROM alpine:3.20 AS export

WORKDIR /out
COPY --from=build /src/apps/web/dist ./web
COPY --from=build /src/apps/admin/dist ./admin
