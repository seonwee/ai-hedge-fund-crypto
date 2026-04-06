## Plan: Pydantic Portfolio Extraction

把当前 Portfolio 字典抽离成独立 Pydantic 模型，并替换项目内所有使用点；在独立分支 `refactor/portfolio-pydantic` 完成，按你要求不顺带修复 `risk_management_node` 里的 `cost_basis` 逻辑问题，先确保“结构迁移后行为一致”。

**Steps**
1. Phase A - Baseline and branch  
在新分支 `refactor/portfolio-pydantic` 开工。
2. Phase B - Introduce model layer  
新增 Portfolio 领域模型（Pydantic），包含 `Portfolio`、`Position`、`RealizedGains`，并提供 `from_dict` / `to_dict` 适配方法，保证和现有 graph/data 流兼容。
3. Phase C - Migrate all call sites  
先迁移回测初始化和交易执行（buy/sell/short/cover）读写路径，再迁移 Agent 注入与图节点读取，最后统一提示词填充来源，去掉分散的 `portfolio.get(..., default)` 兜底写法。
4. Phase D - Verify behavioral parity  
补充最小测试（模型 round-trip + 四类交易路径），跑主流程冒烟并对比迁移前后账户状态与决策输入一致性。
5. Phase E - Scope guard before commit  
提交前检查改动仅覆盖 Portfolio 结构及使用点，并按仓库约定执行变更影响检查。

**Relevant files**
- [main.py](main.py) - 顶层 portfolio 初始化入口对齐模型化。
- [src/backtest/backtester.py](src/backtest/backtester.py) - 组合初始化、交易执行、估值路径的核心迁移。
- [src/agent/agent.py](src/agent/agent.py) - `run` 入参与 graph 注入点类型收敛。
- [src/graph/portfolio_management_node.py](src/graph/portfolio_management_node.py) - 提示词填充字段改为统一模型读取。
- [src/graph/state.py](src/graph/state.py) - 在不破坏 reducer 的前提下补充 Portfolio 语义约束（类型注解层面）。
- [src/graph/risk_management_node.py](src/graph/risk_management_node.py) - 仅做结构适配，不改你排除的业务逻辑。
- [pyproject.toml](pyproject.toml) - 如缺失测试依赖，补最小测试运行能力。
- [src/test/test_merged_dicts.py](src/test/test_merged_dicts.py) - 保留并补充 Portfolio 相关测试文件（新增文件放在同目录）。

**Verification**
1. 创建并切换分支 `refactor/portfolio-pydantic`。
2. 记录迁移前基线（回测一次并保存关键账户字段）。
3. 运行新增/更新测试，覆盖模型转换与四类交易动作。
4. 执行主流程冒烟，核对迁移前后状态与下游提示词输入是否一致。
5. 检查 git 变更范围只包含 Portfolio 模型化相关文件。
6. 提交前执行仓库约定的影响检查流程。

**Decisions**
- 分支名确认：`refactor/portfolio-pydantic`。
- 范围确认：只做结构迁移，不顺带修复 `cost_basis` 业务逻辑。
- 迁移原则：优先“行为不变”，再做后续业务修复与止盈止损扩展。
