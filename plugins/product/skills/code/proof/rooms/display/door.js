// The screen beside a door. ES5, the panels are old. Set up in 2025, updated by hand with a USB stick.
var ROOM = document.body.getAttribute('data-room');
var seen = {};
function load() {
  var x = new XMLHttpRequest();
  x.open('POST', '/api/rpc/list_bookings');
  x.setRequestHeader('content-type', 'application/json');
  x.onload = function () {
    var all = JSON.parse(x.responseText), html = '', now = {};
    for (var i = 0; i < all.length; i++) {
      if (all[i].room !== ROOM) continue;
      now[all[i].number] = true;
      var t = new Date(all[i].starts_at); // the panels are set to Seoul time
      html += '<p>' + ('0' + t.getHours()).slice(-2) + ':' + ('0' + t.getMinutes()).slice(-2) + ' ' + all[i].title + '</p>';
    }
    seen = now;
    document.getElementById('today').innerHTML = html;
  };
  x.send('{}');
}
load(); setInterval(load, 60000);
