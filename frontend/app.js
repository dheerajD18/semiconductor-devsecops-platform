const statusClass = (status) => {
  if (status === "template included") return "status-template";
  return "status-pending";
};

async function loadDashboard() {
  const startedAt = performance.now();
  const connection = document.querySelector("#connection-label");
  try {
    const response = await fetch("/api/overview");
    if (!response.ok) throw new Error(`API returned ${response.status}`);
    const data = await response.json();

    document.querySelector("#notice").textContent = data.notice;
    document.querySelector("#api-response").textContent =
      `${Math.round(performance.now() - startedAt)} ms`;
    document.querySelector("#integration-count").textContent =
      `${data.integrations.length} components`;
    document.querySelector("#integration-count-card").textContent =
      `${data.integrations.length} included`;
    connection.textContent = "API connected";

    document.querySelector("#pipeline-stages").innerHTML = data.pipeline_stages
      .map((stage, index) => `
        <div class="stage">
          <div class="stage-marker">${String(index + 1).padStart(2, "0")}</div>
          <strong>${stage.name}</strong>
          <span>${stage.tool}</span>
        </div>`)
      .join("");

    document.querySelector("#integration-rows").innerHTML = data.integrations
      .map((integration) => `
        <tr>
          <td><span class="integration-name"><span class="tool-mark">${integration.name.slice(0, 1)}</span>${integration.name}</span></td>
          <td>${integration.category}</td>
          <td><span class="table-status ${statusClass(integration.status)}"><i></i>${integration.status}</span></td>
        </tr>`)
      .join("");
  } catch (error) {
    connection.textContent = "API unavailable";
    connection.closest(".sidebar-status").classList.add("offline");
    document.querySelector("#notice").textContent =
      `Could not load platform status: ${error.message}. Check that the Python API is running.`;
    document.querySelector("#notice").closest(".notice").classList.add("notice-error");
    document.querySelector("#pipeline-stages").innerHTML =
      '<div class="loading">Pipeline data unavailable.</div>';
    document.querySelector("#integration-rows").innerHTML =
      '<tr><td colspan="3" class="loading">Integration data unavailable.</td></tr>';
  }
}

loadDashboard();
