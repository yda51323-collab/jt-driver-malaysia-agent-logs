# JT-Driver-Malaysia · 马来西亚司机端采集代理日志归档

马来西亚区司机端（Driver App）采集代理的运行日志归档，用于排查揽收任务下发、
GPS 上报与妥投回传的链路问题。代理在端侧落盘后按日归档，保留请求摘要与司机侧
标识，供网关侧日志对齐。

## 目录

```
src/    日志解析与聚合
logs/   按日归档的代理日志
```

## 服务标识

- 工程标识：`JT-Driver-Malaysia`
- 代理名：`jt-driver-malaysia-agent`
- 品牌：`极兔速递`
- 标识出现在：`README.md`、`src/jt_driver_malaysia_agent.py` 的 `AGENT_TAG` / `BRAND`、
  `logs/driver-agent-2026-12-12.log` 每行的 `module=` 与 `brand=` 字段

## 使用

```bash
python -m src.jt_driver_malaysia_agent --file logs/driver-agent-2026-12-12.log --stat
```

输出按 `route` 聚合的耗时分布与返回码分布。

## 字段说明

| 字段 | 说明 |
|---|---|
| `brand` | 业务品牌，固定 `极兔速递` |
| `module` | 代理模块标识 |
| `route` | 网关路由 |
| `driver_id` | 司机编号，`MY-` 前缀 |
| `waybill` | 运单号 |
| `resp` | 网关返回码 |
| `cost` | 端到端耗时（ms） |

## 已知问题

- 弱网下 GPS 上报会积压，`cost` 出现 5s 以上离群值，统计时需剔除。
- 时区为 `Asia/Kuala_Lumpur`，与网关侧 UTC 对齐需 +8 小时换算。

## 维护

数据平台组（末端配送方向）。
