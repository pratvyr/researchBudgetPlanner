import json
TASKS=[{"name":"literature scan","tokens":2000,"minutes":30,"value":8},
{"name":"deep dive datasheets","tokens":3000,"minutes":45,"value":9},
{"name":"competitor sweep","tokens":1500,"minutes":20,"value":5},
{"name":"write report","tokens":1000,"minutes":25,"value":7},
{"name":"fact check claims","tokens":1200,"minutes":15,"value":6}]
def plan(tasks=TASKS,token_budget=6000,minute_budget=90,reserve_pct=10):
    if token_budget<=0 or minute_budget<=0: raise ValueError("budgets must be positive")
    usable_t=int(token_budget*(100-reserve_pct)/100)
    ranked=sorted(tasks,key=lambda t:-(t["value"]/(t["tokens"]/1000+t["minutes"]/10)))
    chosen=[]; skipped=[]; used_t=used_m=0
    for t in ranked:
        if used_t+t["tokens"]<=usable_t and used_m+t["minutes"]<=minute_budget:
            chosen.append(t); used_t+=t["tokens"]; used_m+=t["minutes"]
        else: skipped.append(t["name"])
    return {"chosen":[c["name"] for c in chosen],"skipped":skipped,
      "tokens_used":used_t,"minutes_used":used_m,"value":sum(c["value"] for c in chosen),
      "needs_approval":token_budget>20000,
      "audit":[f"{reserve_pct}% token reserve held","greedy by value density"]}
def run_demo(): return json.dumps(plan(),indent=2)
