function toggleText() {
  const moreText = document.getElementById("moreText");
  const btn = event.target;
  if (moreText.style.display === "none") {
    moreText.style.display = "block";
    btn.innerText = "Show less";
  } else {
    moreText.style.display = "none";
    btn.innerText = "Read more";
  }
}
