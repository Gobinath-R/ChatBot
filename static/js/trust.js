(() => {
  const header = document.querySelector(".site-header");
  const navToggle = document.querySelector(".nav-toggle");
  const mobileNav = document.getElementById("mobile-nav");
  const form = document.getElementById("trust-request-form");
  const success = document.getElementById("form-success");
  const statusEl = document.getElementById("form-status");
  const progressBar = document.getElementById("form-progress-bar");
  const resetBtn = document.getElementById("reset-form");

  let currentStep = 1;
  const totalSteps = 3;

  const revealNodes = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.16, rootMargin: "0px 0px -8% 0px" }
    );
    revealNodes.forEach((node, index) => {
      node.style.transitionDelay = `${Math.min(index % 5, 3) * 60}ms`;
      observer.observe(node);
    });
  } else {
    revealNodes.forEach((node) => node.classList.add("is-visible"));
  }

  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 12);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  if (navToggle && mobileNav) {
    navToggle.addEventListener("click", () => {
      const open = mobileNav.classList.toggle("is-open");
      mobileNav.hidden = !open;
      navToggle.setAttribute("aria-expanded", String(open));
      navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });

    mobileNav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        mobileNav.classList.remove("is-open");
        mobileNav.hidden = true;
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.setAttribute("aria-label", "Open menu");
      });
    });
  }

  function setStep(step, { focus = true } = {}) {
    currentStep = step;
    form.querySelectorAll(".form-step").forEach((panel) => {
      const active = Number(panel.dataset.step) === step;
      panel.classList.toggle("is-active", active);
      panel.hidden = !active;
    });

    document.querySelectorAll("[data-step-indicator]").forEach((item) => {
      const value = Number(item.dataset.stepIndicator);
      item.classList.toggle("is-active", value === step);
      item.classList.toggle("is-complete", value < step);
    });

    if (progressBar) {
      progressBar.style.width = `${(step / totalSteps) * 100}%`;
    }

    if (focus) {
      const activePanel = form.querySelector(`.form-step[data-step="${step}"]`);
      const focusable = activePanel?.querySelector("input, select, textarea, button");
      focusable?.focus({ preventScroll: true });
    }
  }

  function clearErrors(scope) {
    scope.querySelectorAll(".field-error").forEach((el) => {
      el.hidden = true;
      el.textContent = "";
    });
    scope.querySelectorAll(".field, .doc-fieldset").forEach((el) => {
      el.classList.remove("is-invalid");
    });
  }

  function showError(id, message) {
    const error = document.getElementById(`${id}-error`);
    const field = document.getElementById(id)?.closest(".field");
    if (error) {
      error.hidden = false;
      error.textContent = message;
    }
    if (field) field.classList.add("is-invalid");
  }

  function validateEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  function validateStep(step) {
    const panel = form.querySelector(`.form-step[data-step="${step}"]`);
    clearErrors(panel);
    let valid = true;

    if (step === 1) {
      const fullName = form.full_name.value.trim();
      const email = form.email.value.trim();
      const company = form.company.value.trim();
      const role = form.role.value;

      if (!fullName) {
        showError("full_name", "Please enter your full name.");
        valid = false;
      }
      if (!email) {
        showError("email", "Please enter your work email.");
        valid = false;
      } else if (!validateEmail(email)) {
        showError("email", "Enter a valid email address.");
        valid = false;
      }
      if (!company) {
        showError("company", "Please enter your company or firm.");
        valid = false;
      }
      if (!role) {
        showError("role", "Select the role that best describes you.");
        valid = false;
      }
    }

    if (step === 2) {
      const docs = [...form.querySelectorAll('input[name="documents"]:checked')];
      const fieldset = form.querySelector(".doc-fieldset");
      if (!docs.length) {
        const error = document.getElementById("documents-error");
        if (error) {
          error.hidden = false;
          error.textContent = "Select at least one document or summary.";
          error.setAttribute("role", "alert");
        }
        fieldset?.classList.add("is-invalid");
        fieldset?.scrollIntoView({ behavior: "smooth", block: "nearest" });
        valid = false;
      }
    }

    if (step === 3) {
      const intendedUse = form.intended_use.value.trim();
      if (!intendedUse) {
        showError("intended_use", "Tell us briefly how you will use these materials.");
        valid = false;
      }
      if (!form.nda_consent.checked) {
        const error = document.getElementById("nda_consent-error");
        if (error) {
          error.hidden = false;
          error.textContent = "Confidentiality acknowledgement is required.";
        }
        valid = false;
      }
      if (!form.privacy_consent.checked) {
        const error = document.getElementById("privacy_consent-error");
        if (error) {
          error.hidden = false;
          error.textContent = "Privacy consent is required to process this request.";
        }
        valid = false;
      }
    }

    return valid;
  }

  form?.querySelectorAll('input[name="documents"]').forEach((input) => {
    input.addEventListener("change", () => {
      const fieldset = form.querySelector(".doc-fieldset");
      const error = document.getElementById("documents-error");
      if ([...form.querySelectorAll('input[name="documents"]:checked')].length) {
        fieldset?.classList.remove("is-invalid");
        if (error) {
          error.hidden = true;
          error.textContent = "";
        }
      }
    });
  });

  form?.querySelectorAll("[data-next]").forEach((button) => {
    button.addEventListener("click", () => {
      if (!validateStep(currentStep)) return;
      setStep(Math.min(currentStep + 1, totalSteps));
    });
  });

  form?.querySelectorAll("[data-back]").forEach((button) => {
    button.addEventListener("click", () => {
      setStep(Math.max(currentStep - 1, 1));
    });
  });

  function payloadFromForm() {
    const documents = [...form.querySelectorAll('input[name="documents"]:checked')].map(
      (input) => input.value
    );
    return {
      full_name: form.full_name.value.trim(),
      email: form.email.value.trim(),
      company: form.company.value.trim(),
      role: form.role.value,
      documents,
      urgency: form.urgency.value,
      intended_use: form.intended_use.value.trim(),
      nda_consent: form.nda_consent.checked,
      privacy_consent: form.privacy_consent.checked,
    };
  }

  form?.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!validateStep(3)) return;

    const submitBtn = document.getElementById("submit-request");
    submitBtn.disabled = true;
    statusEl.hidden = false;
    statusEl.classList.remove("is-error");
    statusEl.textContent = "Sending your request…";

    try {
      const response = await fetch("/trust/request", {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(payloadFromForm()),
      });
      const data = await response.json().catch(() => ({}));
      if (!response.ok) {
        throw new Error(data.error || "Unable to submit request right now.");
      }

      form.hidden = true;
      success.hidden = false;
      document.getElementById("success-email").textContent = data.email || form.email.value.trim();
      statusEl.hidden = true;
      success.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } catch (error) {
      statusEl.classList.add("is-error");
      statusEl.textContent = error.message || "Something went wrong. Please try again.";
    } finally {
      submitBtn.disabled = false;
    }
  });

  resetBtn?.addEventListener("click", () => {
    form.reset();
    form.hidden = false;
    success.hidden = true;
    statusEl.hidden = true;
    clearErrors(form);
    setStep(1);
  });

  if (form) setStep(1, { focus: false });
})();
