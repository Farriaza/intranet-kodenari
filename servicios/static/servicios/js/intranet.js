document.addEventListener("DOMContentLoaded", () => {
  const modal = document.getElementById("taskModal");
  const openBtn = document.getElementById("openTaskModal");
  const closeBtn = document.getElementById("closeTaskModal");

  if (openBtn && modal) {
    openBtn.addEventListener("click", () => {
      modal.style.setProperty("display", "flex", "important");
    });
  }

  if (closeBtn && modal) {
    closeBtn.addEventListener("click", () => {
      modal.style.display = "none";
    });
  }

  window.addEventListener("click", (event) => {
    if (event.target === modal) {
      modal.style.display = "none";
    }
  });
});

document.addEventListener("DOMContentLoaded", () => {
  const modal = document.getElementById("taskModal");
  const closeBtn = document.getElementById("closeTaskModal");
  const estadoSelect = document.querySelector("select[name='estado']");

  // Botón superior principal
  const openBtn = document.getElementById("openTaskModal");
  if (openBtn && modal) {
    openBtn.addEventListener("click", (e) => {
      e.preventDefault();
      if (estadoSelect) estadoSelect.value = 'todo'; // Por defecto
      modal.style.setProperty("display", "flex", "important");
    });
  }

  // Botones de "+ Añadir una tarjeta" de cada columna
  const addCardBtns = document.querySelectorAll(".trello-add-card");
  addCardBtns.forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const column = btn.closest(".trello-column");
      if (column && estadoSelect) {
        const status = column.getAttribute("data-status");
        estadoSelect.value = status; // Preselecciona la columna actual
      }
      if (modal) {
        modal.style.setProperty("display", "flex", "important");
      }
    });
  });

  if (closeBtn && modal) {
    closeBtn.addEventListener("click", () => {
      modal.style.display = "none";
    });
  }

  window.addEventListener("click", (event) => {
    if (event.target === modal) {
      modal.style.display = "none";
    }
  });
});