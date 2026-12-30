// Make horizontally scrollable code blocks reachable by keyboard
const focusScrollableCode = () => {
  for (const pre of document.querySelectorAll("pre, .pf-table")) {
    if (pre.scrollWidth > pre.clientWidth) pre.tabIndex = 0;
    else pre.removeAttribute("tabindex");
  }
};
window.addEventListener("load", focusScrollableCode);
window.addEventListener("resize", focusScrollableCode);
