// Make horizontally scrollable code blocks reachable by keyboard
const focusScrollableCode = () => {
  for (const pre of document.querySelectorAll("pre, .pf-table")) {
    if (pre.scrollWidth > pre.clientWidth) pre.tabIndex = 0;
    else pre.removeAttribute("tabindex");
  }
};
window.addEventListener("load", focusScrollableCode);
window.addEventListener("resize", focusScrollableCode);

// English pages: set the language and keep navigation in English
if (location.pathname.startsWith("/en/")) {
  document.documentElement.lang = "en";
  for (const a of document.querySelectorAll("a.nav-link, a.navbar-brand")) {
    const path = a.getAttribute("href");
    if (["/", "/projects/", "/cv/"].includes(path)) a.setAttribute("href", "/en" + path);
    if (path === "/" && location.pathname === "/en/") a.parentElement.classList.add("active");
  }
}
