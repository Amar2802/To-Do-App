document.addEventListener("DOMContentLoaded", function () {
    // Confirm before deleting a task
    const deleteForms = document.querySelectorAll(".delete-task-form");
    deleteForms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            const taskTitle = form.getAttribute("data-task-title") || "this task";
            const confirmed = window.confirm(
                `Are you sure you want to delete "${taskTitle}"?`
            );
            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

    // Automatically dismiss flash alerts after 4 seconds
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach(function (alertEl) {
        setTimeout(function () {
            if (window.bootstrap && window.bootstrap.Alert) {
                const bsAlert = window.bootstrap.Alert.getOrCreateInstance(alertEl);
                bsAlert.close();
            }
        }, 4000);
    });
});
