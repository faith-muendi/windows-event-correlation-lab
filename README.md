---

## 📊 Correlation Results

This lab correlated **Sysmon**, **PowerShell**, and **Security** logs from a Windows host.

| Log Source | Description | Count |
|-------------|--------------|-------|
| Sysmon | Process creation & system activity | ✅ |
| PowerShell | Script execution & command tracing | ✅ |
| Security | Logon & privilege escalation tracking | ✅ |

### Example Chart
![Correlation Chart](screenshots/correlation_chart.png)

---

## 💡 Key Takeaways
- Cross-correlation of Sysmon and PowerShell logs reveals attacker behavior chains  
- Detects PowerShell spawned from explorer.exe or system services  
- Demonstrates SOC analysis and detection engineering workflow  

---
# Windows Event Correlation Lab
