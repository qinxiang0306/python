import asyncio
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from typing import Any
from urllib.parse import urlparse,parse_qs

from models import Task,DailyLog
from storage import JsonStorage,async_backup_snapshot,logger

storage = JsonStorage("journal_date.json")


def build_summary(date:dict[str,list[dict[str,Any]]]) -> list[dict[str,Any]]:
    """04. 循环 + 05. 字典/集合：按日期汇总每日做了什么、关联了哪些任务、起止时间与总时长"""
    task_lookup = {t["task_id"]: t for t in date["tasks"]}
    grouped: dict[str,dict[str,Any]] = defaultdict(lambda: {
        "date":"",
        "total_minutes":0,
        "earliest_start": "23:59",
        "latest_end": "00:00",
        "related_tasks": set(),
        "items": []
    })
    for log in date["daily_logs"]:
        d = log["date"]
        entry = grouped[d]
        entry["date"] = d
        mins = int(log.get("spent_minutes", 0))
        entry["total_minutes"] += mins

        if log["start_time"] < entry["earliest_start"]:
            entry["earliest_start"] = log["start_time"]
        if log["end_time"] > entry["latest_end"]:
            entry["latest_end"] = log["end_time"]

        task_info = task_lookup.get(log["task_id"])
        task_title = task_info["title"] if task_info else "(任务已移除)"
        entry["related_tasks"].add(task_title)
        entry["items"].append({
            **log,
            "task_title":task_title,
            "task_status": task_info["status"] if task_info else "未知"
        })

    #按日期倒序整理返回
    result = []
    for d in sorted(grouped.keys(),reverse=True):
        row = grouped[d]
        row["related_tasks"] = sorted(list(row["related_tasks"]))
        result.append(row)
    return result

HTML_PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <title>python 15项知识实战 · 学习任务与每日日志本</title>
  <style>
    body { font-family: -apple-system,BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f5f7fa; margin: 0; padding: 24px; color: #1f2937; }
    .container { max-width: 1120px; margin: 0 auto; }
    h1{ margin-bottom: 6px; font-size: 14px; }
    .sub { color: #6b7280; margin-bottom: 20p; font-size: 14px; }
    .grid { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 20px; }
    .card { background: #fff; border-radius: 12px; padding: 18px; box-shadow: 0 2px 10px rgba(0,0,0,0.05); margin-bottom: 20px; }
    .card h2 { margin-top: 0; font-size: 18px; border-bottom: 1px solid #eee; padding-bottom: 10px; }
    .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px; }
    input, select, textarea { width: 100%; box-sizing: border-box; padding: 8px 10px; border: 1px solid #d1d5db; border-radius: 6px; font-size: 14px; }
    button { background: #2563eb; color: #fff; border: none; padding: 8px 14px; border-radius: 6px; cursor: pointer; font-size: 13px; }
    button:hover { background: #1d4ed8; }
    button.secondary { background: #6b7280; }
    button.danger { background: #dc2626; }
    button.success { background: #059669; }
    .task-item { border: 1px solid #e5e7eb; border-radius: 8px; padding: 12px; margin-bottom: 10px; }
    .task-header { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
    .badge { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 12px; background: #dbeafe; color: #1e40af; }
    .badge.done { background: #d1fae5; color: #065f46; }
    .meta { font-size: 12px; color: #6b7280; margin: 6px 0; }
    .actions { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
    .summary-day { border-left: 4px solid #2563eb; background: #f8fafc; padding: 12px; border-radius: 6px; margin-bottom: 12px; }
    .modal { display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.45); align-items: center; justify-content: center; }
    .modal.open { display: flex; }
    .modal-box { background: #fff; padding: 20px; border-radius: 12px; width: 460px; max-width: 92%; }
  </style>
</head>
<body>
<div class="container">
  <h1>Python 15项知识全栈实战 · 学习日志本</h1>
  <div class="sub">串联：任务增删改查(API + JSON存储) ＋ 每日学习记录关联任务 ＋ 起止时间与每日汇总</div>

  <div class="grid">
    <!-- 左侧：学习任务管理 -->
    <div>
      <div class="card">
        <h2>新增 / 编辑学习任务</h2>
        <input type="hidden" id="editTaskId" />
        <div class="form-row">
          <input id="taskTitle" placeholder="任务名称（如：掌握 JSON 与 CSV 处理）" />
          <select id="taskCategory">
            <option value="一、语法与控制流基础">一、语法与控制流基础 (01-05)</option>
            <option value="二、模块化、数据读写与异常处理">二、模块化、数据读写与异常处理 (06-10)</option>
            <option value="三、面向对象与工程化进阶">三、面向对象与工程化进阶 (11-15)</option>
          </select>
        </div>
        <div class="form-row">
          <div><label class="meta">任务开始时间</label><input type="datetime-local" id="taskStart" /></div>
          <div><label class="meta">任务结束时间</label><input type="datetime-local" id="taskEnd" /></div>
        </div>
        <div class="form-row">
          <select id="taskStatus">
            <option value="未开始">未开始</option>
            <option value="进行中" selected>进行中</option>
            <option value="已完成">已完成</option>
          </select>
          <input id="taskNote" placeholder="任务详情 / 验收标准备注" />
        </div>
        <div class="actions">
          <button onclick="saveTask()">保存任务</button>
          <button class="secondary" onclick="resetTaskForm()">清空表单</button>
          <button class="success" onclick="exportCsv()">导出每日汇总 CSV</button>
        </div>
      </div>

      <div class="card">
        <h2>学习任务列表（支持详情、修改、完成、删除）</h2>
        <div id="taskList"></div>
      </div>
    </div>

    <!-- 右侧：每日学习记录与按日汇总 -->
    <div>
      <div class="card">
        <h2>记录今日做了什么（关联任务）</h2>
        <div class="form-row">
          <input type="date" id="logDate" />
          <select id="logTaskSelect"></select>
        </div>
        <div class="form-row">
          <div><label class="meta">今日开始时间</label><input type="time" id="logStart" value="19:00" /></div>
          <div><label class="meta">今日结束时间</label><input type="time" id="logEnd" value="20:30" /></div>
        </div>
        <textarea id="logContent" rows="2" placeholder="写下今天具体完成了哪些代码或对齐了哪几个知识点..."></textarea>
        <div class="actions">
          <button onclick="addDailyLog()">提交今日日志</button>
        </div>
      </div>

      <div class="card">
        <h2>每日学习汇总（自动关联任务与起止时段）</h2>
        <div id="dailySummary"></div>
      </div>
    </div>
  </div>
</div>

<!-- 任务详情弹窗 -->
<div class="modal" id="detailModal">
  <div class="modal-box">
    <h3 id="detailTitle" style="margin-top:0;">任务详情</h3>
    <div id="detailBody" style="font-size:14px; line-height:1.7;"></div>
    <div class="actions" style="margin-top:14px;">
      <button onclick="closeModal()">关闭</button>
    </div>
  </div>
</div>

<script>
  const fmtInputDT = (str) => str ? str.replace(" ", "T") : "";
  const fmtApiDT = (str) => str ? str.replace("T", " ") : "";

  function initDefaults() {
    const today = new Date().toISOString().slice(0, 10);
    document.getElementById("logDate").value = today;
    document.getElementById("taskStart").value = today + "T09:00";
    document.getElementById("taskEnd").value = today + "T18:00";
  }

  async function loadDashboard() {
    const res = await fetch("/api/dashboard");
    const data = await res.json();
    renderTasks(data.tasks);
    renderSummary(data.summary);
  }

  function renderTasks(tasks) {
    const listEl = document.getElementById("taskList");
    const selectEl = document.getElementById("logTaskSelect");
    listEl.innerHTML = "";
    selectEl.innerHTML = "";

    tasks.forEach(t => {
      const opt = document.createElement("option");
      opt.value = t.task_id;
      opt.textContent = `[${t.status}] ${t.title}`;
      selectEl.appendChild(opt);

      const div = document.createElement("div");
      div.className = "task-item";
      div.innerHTML = `
        <div class="task-header">
          <strong>${t.title}</strong>
          <span class="badge ${t.status === '已完成' ? 'done' : ''}">${t.status}</span>
        </div>
        <div class="meta">模块：${t.category} ｜ 计划跨度：${t.duration_hours ?? 0} 小时</div>
        <div class="meta">开始：${t.start_time} &nbsp;→&nbsp; 结束：${t.end_time}</div>
        <div class="actions">
          <button class="secondary" onclick="viewDetail('${t.task_id}')">详情</button>
          <button onclick="editTask('${t.task_id}')">修改</button>
          <button class="success" onclick="markDone('${t.task_id}')">标记完成</button>
          <button class="danger" onclick="deleteTask('${t.task_id}')">删除</button>
        </div>
      `;
      listEl.appendChild(div);
    });
  }

  function renderSummary(summary) {
    const el = document.getElementById("dailySummary");
    if (!summary.length) {
      el.innerHTML = "<p class='meta'>暂无每日日志，快在上方添加一条吧！</p>";
      return;
    }
    el.innerHTML = summary.map(day => `
      <div class="summary-day">
        <div><strong>📅 ${day.date}</strong>（总投入 <strong>${day.total_minutes}</strong> 分钟）</div>
        <div class="meta">当日时段：${day.earliest_start} ～ ${day.latest_end}</div>
        <div class="meta">关联任务：${day.related_tasks.join("、")}</div>
        <ul style="margin:8px 0 0 18px; padding:0; font-size:13px;">
          ${day.items.map(i => `
            <li style="margin-bottom:4px;">
              <strong>[${i.task_title}]</strong> (${i.start_time}-${i.end_time})：${i.what_i_did}
              <a href="javascript:void(0)" style="color:#dc2626; margin-left:6px;" onclick="deleteLog('${i.log_id}')">[删]</a>
            </li>
          `).join("")}
        </ul>
      </div>
    `).join("");
  }

  async function saveTask() {
    const id = document.getElementById("editTaskId").value;
    const payload = {
      title: document.getElementById("taskTitle").value,
      category: document.getElementById("taskCategory").value,
      start_time: fmtApiDT(document.getElementById("taskStart").value),
      end_time: fmtApiDT(document.getElementById("taskEnd").value),
      status: document.getElementById("taskStatus").value,
      note: document.getElementById("taskNote").value
    };
    const url = id ? `/api/tasks?id=${id}` : "/api/tasks";
    const method = id ? "PUT" : "POST";
    const res = await fetch(url, { method, headers: {"Content-Type": "application/json"}, body: JSON.stringify(payload) });
    const out = await res.json();
    if (!res.ok) return alert(out.error || "操作失败");
    resetTaskForm();
    loadDashboard();
  }

  async function viewDetail(id) {
    const res = await fetch(`/api/tasks?id=${id}`);
    const t = await res.json();
    document.getElementById("detailTitle").textContent = t.title;
    document.getElementById("detailBody").innerHTML = `
      <div><strong>任务ID：</strong>${t.task_id}</div>
      <div><strong>所属板块：</strong>${t.category}</div>
      <div><strong>当前状态：</strong>${t.status}</div>
      <div><strong>开始时间：</strong>${t.start_time}</div>
      <div><strong>结束时间：</strong>${t.end_time}（跨度 ${t.duration_hours} 小时）</div>
      <div><strong>备注说明：</strong>${t.note || "无"}</div>
      <div><strong>关联每日记录数：</strong>${t.logs.length} 条</div>
    `;
    document.getElementById("detailModal").classList.add("open");
  }

  function closeModal() { document.getElementById("detailModal").classList.remove("open"); }

  async function editTask(id) {
    const res = await fetch(`/api/tasks?id=${id}`);
    const t = await res.json();
    document.getElementById("editTaskId").value = t.task_id;
    document.getElementById("taskTitle").value = t.title;
    document.getElementById("taskCategory").value = t.category;
    document.getElementById("taskStart").value = fmtInputDT(t.start_time);
    document.getElementById("taskEnd").value = fmtInputDT(t.end_time);
    document.getElementById("taskStatus").value = t.status;
    document.getElementById("taskNote").value = t.note;
  }

  async function markDone(id) {
    await fetch(`/api/tasks?id=${id}`, {
      method: "PUT",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ status: "已完成" })
    });
    loadDashboard();
  }

  async function deleteTask(id) {
    if (!confirm("确定删除该任务吗？")) return;
    await fetch(`/api/tasks?id=${id}`, { method: "DELETE" });
    loadDashboard();
  }

  function resetTaskForm() {
    document.getElementById("editTaskId").value = "";
    document.getElementById("taskTitle").value = "";
    document.getElementById("taskNote").value = "";
    document.getElementById("taskStatus").value = "进行中";
  }

  async function addDailyLog() {
    const payload = {
      date: document.getElementById("logDate").value,
      task_id: document.getElementById("logTaskSelect").value,
      start_time: document.getElementById("logStart").value,
      end_time: document.getElementById("logEnd").value,
      what_i_did: document.getElementById("logContent").value
    };
    const res = await fetch("/api/logs", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(payload) });
    const out = await res.json();
    if (!res.ok) return alert(out.error || "添加失败");
    document.getElementById("logContent").value = "";
    loadDashboard();
  }

  async function deleteLog(id) {
    await fetch(`/api/logs?id=${id}`, { method: "DELETE" });
    loadDashboard();
  }

  async function exportCsv() {
    const res = await fetch("/api/export-csv", { method: "POST" });
    const out = await res.json();
    alert("已导出 CSV 汇总报表至：\\n" + out.path);
  }

  initDefaults();
  loadDashboard();
</script>
</body>
</html>
"""

class JournalHTTPHandler(BaseHTTPRequestHandler):
    def _send_json(self,status: int, playload: Any) -> None:
        raw = json.dumps(playload,ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path == "/":
            page = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)
            return

        data = storage.load_all()

        # 汇总看板接口： 任务列表 + 每日关联汇总
        if parsed.path == "/api/dashboard":
            tasks = [Task(**{k: v for k, v in t.items() if k != "duration_hours"}).to_dict() for t in data["tasks"]]
            self._send_json(200,{"tasks": tasks,"summary":build_summary(data)})
            return

        # 任务列表 或 单个任务详情
        if parsed.path == "/api/tsdks":
            task_id = query.get("id",[None])[0]
            if task_id:
                for t in data["tasks"]:
                    if t["task_id"] == task_id:
                        detail = Task(**{k: v for k, v in t.items() if k != "duration_hours"}).to_dict()
                        detail["log"] = [l for l in data["daily_logs"] if l["task_id"] == task_id]
                        self._send_json(200,detail)
                        return
                self._send_json(404,{"error": "未找到对应任务"})
            else:
                self._send_json(200,data["tasks"])
            return

        self._send_json(404,{"error":"接口不存在"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        data = storage.load_all()

        try:
            body = self._read_json_body()

            #新增任务
            if parsed.path == "/api/tasks":
                new_task = Task(
                    title=body.get("title",""),
                    category=body.get("category","一、语法与控制流基础"),
                    start_time=body.get("start_time",""),
                    end_time=body.get("end_time",""),
                    status=body.get("status","进行中"),
                    note=body.get("note",""),
                )
                data["tasks"].append(new_task.to_dict())
                storage.save_all(data)
                asyncio.run(async_backup_snapshot(storage))
                logger.info("新增任务：%s", new_task.title)
                self._send_json(201, new_task.to_dict())
                return

            # 新增每日日志 (关联任务
            if parsed.path == "/api/logs":
                new_log = DailyLog(
                    date=body.get("date",""),
                    task_id=body.get("task_id",""),
                    what_i_did=body.get("what_i_did",""),
                    start_time=body.get("start_time",""),
                    end_time=body.get("end_time",""),
                )
                data["daily_logs"].append(new_log.to_dict())
                storage.save_all(data)
                logger.info("新增每日日志： %s -> 任务 %s", new_log.date, new_log.what_i_did)
                self._send_json(201, new_log.to_dict())
                return

            # 导出 CSV 汇总
            if parsed.path == "/api/export-csv":
                csv_file = storage.export_summary_csv()
                self._send_json(200,{"path":csv_file})
                return
            self._send_json(404,{"error":"接口不存在"})
        except ValueError as e:
            self._send_json(400,{"error":str(e)})
        except Exception as e:
            logger.exception("POST 请求异常")
            self._send_json(500,{"error": f"服务器内部错误：{e}"})

    def _read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        if not raw:
            return {}
        return json.loads(raw.decode("utf-8"))

    def do_PUT(self) -> None:
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        task_id = query.get("id",[None])[0]

        if parsed.path == "/api/tssks" and task_id:
            data = storage.load_all()
            body = self._read_json_body()
            for idx, t in enumerate(data["tasks"]):
                if t["task_id"] == task_id:
                    merged = {**t,**body}
                    updated = Task(
                        task_id=t["task_id"],
                        title=merged["title"],
                        category=merged["category"],
                        start_time=merged["start_time"],
                        end_time=merged["end_time"],
                        status=merged["status"],
                        note=merged.get("note","")
                    )
                    data["tasks"][idx] = updated.to_dict()
                    storage.save_all(data)
                    logger.info("更新任务：%s(%s)",updated.title, updated.category)
                    self._send_json(200, updated.to_dict())
                    return
            self._send_json(404,{"error":"未找到要修改的任务"})
            return

        self._send_json(400,{"error":"缺少有效的任务 ID"})

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        item_id = query.get("id",[None])[0]
        data = storage.load_all()

        if parsed.path == "/api/tssks" and item_id:
            before = len(data["tasks"])
            data["tasks"] = [t for t in data["tasks"] if t["task_id"] != item_id]
            if len(data["tasks"]) < before:
                storage.save_all(data)
                logger.info("删除任务 ID：%s", item_id)
                self._send_json(200, {"deleted": item_id})
                return

        if parsed.path == "/api/logs" and item_id:
            data["daily_logs"] = [l for l in data["daily_logs"] if l["task_id"] != item_id]
            storage.save_all(data)
            logger.info("删除每日日志 ID：%s", item_id)
            self._send_json(200, {"deleted": item_id})
            return

        self._send_json(400,{"error":"无效删除请求"})


# 07. 模块与包： 入口隔离
if __name__ =="__main__":
    server = ThreadingHTTPServer(("127.0.0.1",8000),JournalHTTPHandler)
    logger.info("学习日志本已启动：http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("服务已停止")
        server.server_close()