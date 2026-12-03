(() => {
  const search = document.getElementById("trust-search");
  const table = document.getElementById("trust-table");
  const filters = document.querySelectorAll("[data-filter]");

  function applyFilters() {
    if (!table) return;
    const query = (search?.value || "").trim().toLowerCase();
    const activeFilter =
      document.querySelector("[data-filter].is-active")?.dataset.filter || "all";

    table.querySelectorAll("tbody tr").forEach((row) => {
      const haystack = row.dataset.search || "";
      const attention = row.dataset.attention || "";
      const matchesQuery = !query || haystack.includes(query);
      const matchesFilter =
        activeFilter === "all" ||
        attention === activeFilter ||
        (activeFilter === "approval" && attention === "approval");
      row.hidden = !(matchesQuery && matchesFilter);
    });
  }

  search?.addEventListener("input", applyFilters);
  filters.forEach((chip) => {
    chip.addEventListener("click", () => {
      filters.forEach((item) => item.classList.remove("is-active"));
      chip.classList.add("is-active");
      applyFilters();
    });
  });

  const tabs = document.querySelectorAll(".tab");
  const panels = document.querySelectorAll(".tab-panel");

  function activateTab(name) {
    tabs.forEach((tab) => {
      const active = tab.dataset.tab === name;
      tab.classList.toggle("is-active", active);
      tab.setAttribute("aria-selected", String(active));
    });
    panels.forEach((panel) => {
      const active = panel.id === `panel-${name}`;
      panel.classList.toggle("is-active", active);
      panel.hidden = !active;
    });
  }

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => activateTab(tab.dataset.tab));
  });

  if (window.location.hash) {
    const hash = window.location.hash.replace("#", "");
    if (document.getElementById(`panel-${hash}`)) {
      activateTab(hash);
    }
  }

  function currentTrustId() {
    return document.body.dataset.trustId || "";
  }

  document.querySelectorAll("[data-approve]").forEach((button) => {
    button.addEventListener("click", async () => {
      const distId = button.dataset.approve;
      const trustId = currentTrustId();
      const status = document.getElementById("approve-status");
      button.disabled = true;
      try {
        const response = await fetch(`/trust/${trustId}/distributions/${distId}/approve`, {
          method: "POST",
          headers: { Accept: "application/json" },
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || "Approval failed");
        const row = button.closest("tr");
        const badge = row?.querySelector(".badge");
        if (badge) {
          badge.className = "badge info";
          badge.textContent = "Approved";
        }
        button.replaceWith(Object.assign(document.createElement("span"), {
          className: "muted",
          textContent: "—",
        }));
        if (status) {
          status.hidden = false;
          status.classList.remove("is-error");
          status.textContent = data.message || "Distribution approved and logged.";
        }
      } catch (error) {
        if (status) {
          status.hidden = false;
          status.classList.add("is-error");
          status.textContent = error.message;
        }
        button.disabled = false;
      }
    });
  });

  const modal = document.getElementById("decision-modal");
  const openDecision = document.getElementById("log-decision");
  const decisionForm = document.getElementById("decision-form");

  openDecision?.addEventListener("click", () => {
    if (modal) modal.hidden = false;
  });

  document.querySelectorAll("[data-close-modal]").forEach((button) => {
    button.addEventListener("click", () => {
      if (modal) modal.hidden = true;
    });
  });

  modal?.addEventListener("click", (event) => {
    if (event.target === modal) modal.hidden = true;
  });

  decisionForm?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const trustId = currentTrustId();
    const formData = new FormData(decisionForm);
    const payload = {
      title: String(formData.get("title") || "").trim(),
      note: String(formData.get("note") || "").trim(),
    };
    const response = await fetch(`/trust/${trustId}/decisions`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload),
    });
    if (response.ok) {
      window.location.reload();
    }
  });

  const portalForm = document.getElementById("portal-request-form");
  portalForm?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const status = document.getElementById("portal-status");
    const trustId = currentTrustId();
    const formData = new FormData(portalForm);
    const payload = {
      purpose: String(formData.get("purpose") || "").trim(),
      amount: Number(formData.get("amount")),
      notes: String(formData.get("notes") || "").trim(),
    };
    try {
      const response = await fetch(`/trust/${trustId}/portal/request`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Request failed");
      if (status) {
        status.hidden = false;
        status.classList.remove("is-error");
        status.textContent = data.message;
      }
      portalForm.reset();
    } catch (error) {
      if (status) {
        status.hidden = false;
        status.classList.add("is-error");
        status.textContent = error.message;
      }
    }
  });
})();
