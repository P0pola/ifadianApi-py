# Afdian API FastAPI

基于 FastAPI 封装的爱发电 API 服务
## 功能

- 按订单号查询订单
- 分页查询订单
- 分页查询赞助者
- 接收爱发电 Webhook 并输出参数到控制台
- 支持通过请求体传入 `user_id` / `token`
- 支持通过 `.env` 配置默认 `user_id` / `token`
- 自动生成 Swagger 文档

## 安装

```bash
pip install -r requirements.txt
```

## 配置 `.env`

复制并修改：

```bash
cp .env.example .env
```

`.env` 内容示例：

```env
AFDIAN_USER_ID=你的用户ID
AFDIAN_TOKEN=你的Token
APP_HOST=127.0.0.1
APP_PORT=8000
WEBHOOK_PATH=/api/afdian/hook
```

说明：

- `AFDIAN_USER_ID`：爱发电开放平台用户 ID
- `AFDIAN_TOKEN`：爱发电开放平台 token
- `APP_HOST`：FastAPI 监听地址
- `APP_PORT`：FastAPI 监听端口
- `WEBHOOK_PATH`：接收爱发电 Webhook 的路径

如果接口请求体中不传 `user_id` / `token`，服务会自动使用 `.env` 中的默认值。

## 启动

```bash
python main.py
```

启动后可访问：

- Swagger UI: `http://127.0.0.1:8000/docs`
- 健康检查: `http://127.0.0.1:8000/health`

## 接口

### 1. 健康检查

- **Method**: `GET`
- **Path**: `/health`

响应：

```json
{
  "status": "ok"
}
```

### 2. 按订单号查询订单

- **Method**: `POST`
- **Path**: `/orders/by-trade`

请求体：

```json
{
  "user_id": "你的用户ID",
  "token": "你的Token",
  "trade_id": "订单号"
}
```

说明：

- `user_id` / `token` 可省略；省略时读取 `.env`
- `trade_id` 必填

成功响应：

```json
{
  "data": {
    "out_trade_no": "202306192009374955565522556",
    "user_id": "123456",
    "plan_id": "7890",
    "month": 1,
    "total_amount": "10.00",
    "show_amount": "10.00",
    "status": 2,
    "remark": "加油",
    "redeem_id": null,
    "product_type": 0,
    "discount": "0.00",
    "sku_detail": [],
    "create_time": 1710000000,
    "plan_title": "基础支持",
    "user_private_id": "private_xxx",
    "address_person": null,
    "address_phone": null,
    "address_address": null
  }
}
```

### 3. 分页查询订单

- **Method**: `POST`
- **Path**: `/orders`

请求体：

```json
{
  "user_id": "你的用户ID",
  "token": "你的Token",
  "page": 1
}
```

成功响应：

```json
{
  "data": {
    "list": [],
    "total_count": 100,
    "total_page": 10,
    "request": null
  }
}
```

### 4. 分页查询赞助者

- **Method**: `POST`
- **Path**: `/sponsors`

请求体：

```json
{
  "user_id": "你的用户ID",
  "token": "你的Token",
  "page": 1
}
```

成功响应：

```json
{
  "data": {
    "list": [],
    "total_count": 20,
    "total_page": 2,
    "request": null
  }
}
```

### 5. 接收爱发电 Webhook

- **Method**: `POST`
- **Path**: 由 `.env` 中的 `WEBHOOK_PATH` 决定，默认 `/api/afdian/hook`

用途：

- 接收爱发电推送的 webhook 请求
- 将原始请求体、解析后的 JSON、以及 `data.order` 输出到控制台
- 当前不做验签、白名单、落库或业务处理

示例请求：

```bash
curl -X POST http://127.0.0.1:8000/api/afdian/hook \
  -H "Content-Type: application/json" \
  -d '{"data":{"order":{"out_trade_no":"test-1"}}}'
```

示例请求体：

```json
{
  "data": {
    "order": {
      "out_trade_no": "test-1"
    }
  }
}
```

成功响应：

```json
{
  "ec": 200,
  "em": "成功"
}
```

控制台输出示例：

```text
[afdian webhook] raw body:
{"data":{"order":{"out_trade_no":"test-1"}}}
[afdian webhook] payload:
{'data': {'order': {'out_trade_no': 'test-1'}}}
[afdian webhook] order:
{'out_trade_no': 'test-1'}
```

## 错误响应

### 业务错误

当爱发电接口返回 `ec != 200` 时，返回 HTTP `400`：

```json
{
  "detail": {
    "ec": 400,
    "em": "签名错误"
  }
}
```

### 上游请求错误

当调用爱发电接口失败时，返回 HTTP `502`：

```json
{
  "detail": "http 500: upstream error"
}
```

### 配置缺失

当请求体未传 `user_id` / `token` 且 `.env` 也未配置时，返回 HTTP `400`：

```json
{
  "detail": "Missing user_id/token and no .env defaults configured"
}
```

## 项目结构

```text
ifadianApi/
├─ afdian_api/
│  ├─ __init__.py
│  ├─ app.py
│  ├─ client.py
│  ├─ config.py
│  ├─ exceptions.py
│  └─ models.py
├─ .env
├─ .env.example
├─ main.py
├─ README.md
└─ requirements.txt
```
