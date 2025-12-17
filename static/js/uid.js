var iframe = document.getElementById("georchestraHeader");

iframe.addEventListener("load", function () {
    console.log('header chargé')
    var uid = iframe.contentWindow.document.getElementsByClassName("logged")[0].innerText.split(" ")[0]
    document.cookie = "uid=" + uid

    if (window.location.href.includes('create-instance') == true) {
        document.getElementById("STARegisterAuthor").value = uid;
        document.getElementById("STAAuthor").value = uid;
    }
});
