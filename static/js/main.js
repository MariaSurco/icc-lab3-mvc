document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".toast").forEach((toastElement) => {
        const toast = new bootstrap.Toast(toastElement, {
            delay: 4200,
            autohide: true,
        });
        toast.show();
    });
});
