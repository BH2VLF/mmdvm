# MMDVM 数据更新程序

面向 MMDVM 热点盒子（Pi-Star 等）的 Windows 桌面工具：扫描局域网盒子、一键登录、下载呼号数据库、汉化联系人并回传更新，支持 P2P 联系人同步。

**当前版本：v2.09** ｜ 平台：Windows 10 / 11（64 位）

![主界面](docs/images/main.png)

## 功能特性

| 功能 | 说明 |
| --- | --- |
| 局域网扫描 | 自动发现开放 SSH(22) 端口的盒子，单击填入登录信息，双击打开设备网页 |
| 一键登录 | 自动识别盒子为国服或 BM 服务器，并把呼号数据库下载到软件目录的 `up` 目录 |
| 联系人编辑 | 按呼号/ID 查询，把姓名、QTH、省份、国家等改为中文，支持同呼号批量修改 |
| 一键更新盒子 | 把 `up` 目录的数据上传到盒子 |
| BI7ANY 大屏 | 勾选后更新时自动生成 `nextionUsers.csv` 并配置 `MMDVMHost.ini` |
| 联系人工具 | 按手台品牌模板生成联系人文件，模板放 `CSV` 目录，结果输出到 `CSV/OUT` |
| P2P 联系人同步 | 多节点之间互相同步 `user.csv` 修改，带去重与后到覆盖判定 |
| 悬停帮助 | 主界面与各子窗口控件均支持鼠标悬停自动显示对应说明 |
| 自动更新检查 | 启动时检查 GitHub Releases 是否有新版本 |

## 界面预览

### 编辑 user.csv

按呼号或 ID 查询后，直接把数字联系人的姓名、QTH 改成中文并提交保存，首次保存会自动备份为 `user.csv.bak`。

![编辑 user.csv](docs/images/edit-user.png)

### P2P 联系人同步设置

配置本机呼号、监听入站、监听端口与引导节点，保存后立即按新配置重启 P2P 节点。

![P2P 同步设置](docs/images/p2p-settings.png)

### 联系人工具

选择目标手台品牌，一键把 `up/user.csv` 转换成该手台可导入的联系人文件。

![联系人工具](docs/images/contact-tool.png)

## 使用流程

1. 点 **开始扫描**，在「发现的设备」中单击填入登录信息（双击可打开设备网页）
2. 点 **登录**，自动识别国服/BM，并下载呼号数据库到 `up` 目录
3. （可选）点 **编辑user.csv**，按呼号查询后把姓名、QTH 改成中文并提交保存；勾选 **BI7ANY大屏** 则生成大屏中文联系人并配置显示
4. 点 **更新盒子**，把 `up` 目录的数据上传到盒子
5. **联系人工具** 用于生成手台联系人文件：模板放 `CSV` 目录，结果在 `CSV/OUT` 目录查找

> 提示：鼠标移到任意按钮或输入框上，会显示该控件的用途说明。

## 运行环境

- Windows 10 / 11（64 位）
- 盒子已开启 SSH（默认用户名 `pi-star`、密码 `raspberry`）
- 运行依赖见 `requirements.txt`；发布包内已随附 `_lib` 依赖目录

## 从源码运行

```bat
pip install -r requirements.txt
python mmdvm_updater.py
```

## 打包 EXE

```bat
pip install pyinstaller
set PYTHONPATH=%cd%\_lib
python -m PyInstaller mmdvm_updater.spec --noconfirm
```

产物位于 `dist\mmdvm_updater.exe`。

## 目录说明

| 目录/文件 | 说明 |
| --- | --- |
| `up/` | 登录后下载的呼号数据库与 `user.csv` |
| `CSV/` | 手台联系人模板，转换结果在 `CSV/OUT` |
| `brand_templates.db` | 品牌模板数据库 |
| `p2p_sync.py` | P2P 联系人同步模块 |
| `docs/images/` | README 界面截图 |
| `output/` | 本地发布包（不纳入版本库） |

## 版本记录

- **v2.09**：界面帮助改为鼠标悬停显示，主界面与子窗口统一提示；录屏脚本版本同步
- **v2.08**：修复 P2P 外连 8 秒超时导致反复重连
- **v2.07**：窗口底部显示版权信息
- **v2.06**：新增 P2P 同步状态窗口
- **v2.05** 及更早：扫描、登录、联系人更新等基础功能

## 版权

版权及开发：**BH2VLF**

源码与版本更新：<https://github.com/BH2VLF/mmdvm>
