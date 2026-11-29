
/* =====================================
   1. MOBILE HAMBURGER MENU
===================================== */

const menuToggle = document.getElementById("menu-toggle");
const navbar = document.querySelector(".navbar");
const navLinks = document.getElementById("primary-navigation");

if (menuToggle && navLinks && navbar) {

    menuToggle.addEventListener("click", function () {

        const isOpen = menuToggle.getAttribute("aria-expanded") === "true";

        menuToggle.setAttribute("aria-expanded", String(!isOpen));

        menuToggle.setAttribute(
            "aria-label",
            isOpen ? "Open navigation menu" : "Close navigation menu"
        );

        navLinks.classList.toggle("is-open");
        navbar.classList.toggle("menu-open");

    });

    navLinks.querySelectorAll("a").forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.classList.remove("is-open");
            navbar.classList.remove("menu-open");

            menuToggle.setAttribute("aria-expanded", "false");
            menuToggle.setAttribute("aria-label", "Open navigation menu");

        });

    });

}


/* =====================================
   2. SMOOTH SCROLLING
===================================== */

document.querySelectorAll('a[href^="#"]').forEach(function (link) {

    link.addEventListener("click", function (event) {

        const targetId = this.getAttribute("href");

        if (!targetId || targetId === "#") {
            return;
        }

        const target = document.querySelector(targetId);

        if (target) {

            event.preventDefault();

            target.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

        }

    });

});


/* =====================================
   3. TYPING ANIMATION
===================================== */

const typingText = document.getElementById("typing-text");

if (typingText) {

    const phrases = [
        "Python & Django Developer",
        "Python Developer",
        "Django Web Developer"
    ];

    let phraseIndex = 0;
    let characterIndex = 0;
    let deleting = false;

    function typeEffect() {

        const currentPhrase = phrases[phraseIndex];

        if (deleting) {

            characterIndex--;

        } else {

            characterIndex++;

        }

        typingText.textContent = currentPhrase.substring(
            0,
            characterIndex
        );

        let speed = deleting ? 45 : 90;

        if (!deleting && characterIndex === currentPhrase.length) {

            deleting = true;
            speed = 1500;

        } else if (deleting && characterIndex === 0) {

            deleting = false;

            phraseIndex = (phraseIndex + 1) % phrases.length;

            speed = 400;

        }

        setTimeout(typeEffect, speed);

    }

    typeEffect();

}


/* =====================================
   4. SCROLL REVEAL ANIMATION
===================================== */

const revealElements = document.querySelectorAll(
    ".section, .hero-content, .hero-image, " +
    ".skill-card, .project-card, .contact-info, " +
    ".contact-action, .about-card, .skills-page-card, " +
    ".contact-page-info, .contact-form-card"
);

if ("IntersectionObserver" in window) {

    const revealObserver = new IntersectionObserver(
        function (entries, observer) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add("visible");

                    observer.unobserve(entry.target);

                }

            });

        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach(function (element) {

        element.classList.add("reveal");

        revealObserver.observe(element);

    });

} else {

    revealElements.forEach(function (element) {

        element.classList.add("visible");

    });

}


/* =====================================
   5. ACTIVE NAVBAR ON SCROLL
===================================== */

const sections = document.querySelectorAll(
    "#home, #about, #skills, #contact"
);

const sectionLinks = document.querySelectorAll(
    ".nav-links a[data-section]"
);

if ("IntersectionObserver" in window && sections.length > 0) {

    const sectionObserver = new IntersectionObserver(
        function (entries) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    const currentId = entry.target.id;

                    sectionLinks.forEach(function (link) {

                        link.classList.toggle(
                            "active",
                            link.dataset.section === currentId
                        );

                    });

                }

            });

        },
        {
            rootMargin: "-25% 0px -60% 0px"
        }
    );

    sections.forEach(function (section) {

        sectionObserver.observe(section);

    });

}


/* =====================================
   6. BACK TO TOP BUTTON
===================================== */

const backToTop = document.getElementById("back-to-top");

if (backToTop) {

    window.addEventListener("scroll", function () {

        if (window.scrollY > 400) {

            backToTop.classList.add("show");

        } else {

            backToTop.classList.remove("show");

        }

    });

    backToTop.addEventListener("click", function () {

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });

}


/* =====================================
   7. CONTACT FORM VALIDATION
===================================== */

const contactForm = document.getElementById("contact-form");
const formFeedback = document.getElementById("form-feedback");

if (contactForm) {

    contactForm.addEventListener("submit", function (event) {

        if (!contactForm.checkValidity()) {

            event.preventDefault();

            contactForm.reportValidity();

            if (formFeedback) {

                formFeedback.textContent =
                    "Please complete all required fields correctly.";

                formFeedback.classList.add("is-error");

            }

            return;

        }

        if (formFeedback) {

            formFeedback.textContent = "Submitting your message...";

            formFeedback.classList.remove("is-error");

        }

    });

}


/* =====================================
   8. DARK / LIGHT MODE TOGGLE
===================================== */

const themeToggle = document.getElementById("theme-toggle");
const savedTheme = localStorage.getItem("portfolio-theme");

if (savedTheme === "light") {

    document.documentElement.setAttribute("data-theme", "light");

}

function updateThemeButton() {

    if (!themeToggle) {
        return;
    }

    const currentTheme =
        document.documentElement.getAttribute("data-theme");

    if (currentTheme === "light") {

        themeToggle.textContent = "☾";
        themeToggle.setAttribute("aria-label", "Switch to dark mode");

    } else {

        themeToggle.textContent = "☀";
        themeToggle.setAttribute("aria-label", "Switch to light mode");

    }

}

updateThemeButton();

if (themeToggle) {

    themeToggle.addEventListener("click", function () {

        const currentTheme =
            document.documentElement.getAttribute("data-theme");

        if (currentTheme === "light") {

            document.documentElement.removeAttribute("data-theme");

            localStorage.setItem("portfolio-theme", "dark");

        } else {

            document.documentElement.setAttribute("data-theme", "light");

            localStorage.setItem("portfolio-theme", "light");

        }

        updateThemeButton();

    });

}
