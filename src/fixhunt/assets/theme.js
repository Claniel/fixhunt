(function () {
  var root = document.documentElement;
  root.className = root.className.replace("no-js", "js");
  try {
    var saved = localStorage.getItem("fixhunt-theme");
    if (saved === "light" || saved === "dark") root.setAttribute("data-theme", saved);
  } catch (e) { /* storage can be blocked, the system theme is used then */ }
})();
