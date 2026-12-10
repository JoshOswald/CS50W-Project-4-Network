document.addEventListener("DOMContentLoaded", function () {
  // Use buttons to toggle between views
  console.log("Test1");
 document.querySelector("#compose-form").addEventListener("submit", (event) => {
   event.preventDefault();
   console.log("Test2");
   submitPost();
 });
 });

function submitPost() {

  var csrfToken = document.querySelector(
    'input[name="csrfmiddlewaretoken"]',
  ).value;

  csrfToken = document.getElementsByName("csrfmiddlewaretoken")[0].value;

    fetch("/post", {
      method: "POST",
      headers: {
        "X-CSRFToken": csrfToken,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        body: document.getElementById("compose-body").value,
      }),
    })
      .then((response) => response.json())
      .then((result) => {
        // Print result
        console.log(result);
        //load_mailbox("sent");
      });
}