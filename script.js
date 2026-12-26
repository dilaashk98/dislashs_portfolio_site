const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.getElementById("nav-links");

if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", String(isOpen));
    menuToggle.setAttribute("aria-label", isOpen ? "Close navigation" : "Open navigation");
  });

  navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navLinks.classList.remove("open");
      menuToggle.setAttribute("aria-expanded", "false");
      menuToggle.setAttribute("aria-label", "Open navigation");
    });
  });
}

// Expand one project at a time.
document.querySelectorAll("[data-project]").forEach((project) => {
  const trigger = project.querySelector(".project-trigger");
  const details = project.querySelector(".project-details");

  trigger.addEventListener("click", () => {
    const shouldOpen = trigger.getAttribute("aria-expanded") !== "true";

    document.querySelectorAll("[data-project]").forEach((otherProject) => {
      const otherTrigger = otherProject.querySelector(".project-trigger");
      const otherDetails = otherProject.querySelector(".project-details");
      otherTrigger.setAttribute("aria-expanded", "false");
      otherDetails.hidden = true;
    });

    if (shouldOpen) {
      trigger.setAttribute("aria-expanded", "true");
      details.hidden = false;
    }
  });
});

// Subtle reveal animation; content remains visible if motion is reduced or JS is unavailable.
const revealItems = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries, currentObserver) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        currentObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  revealItems.forEach((item) => observer.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add("is-visible"));
}

const year = document.getElementById("year");
if (year) year.textContent = new Date().getFullYear();
