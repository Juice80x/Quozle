/* Phones hold on to old copies of home-screen pages. On opening or returning to the game,
   compare this build with the one on the server and load the newer one, but never mid-round. */
{
  const mine = '@@BUILD@@';
  let busy = false, last = 0;
  const idle = () => ['home', 'intro', 'levels', 'past', 'done'].some(id => !document.getElementById(id).hidden) && document.activeElement?.tagName !== 'INPUT';
  const check = async () => {
    if (busy || document.hidden || !idle() || Date.now() - last < 15000) return;
    busy = true; last = Date.now();
    try {
      const res = await fetch('version.json?' + Date.now(), { cache: 'no-store' });
      const { build } = await res.json();
      // One try per build, so a slow server can never cause a reload loop.
      if (/^[0-9a-f]{10}$/.test(build) && build !== mine && sessionStorage.getItem('tried') !== build && idle()) {
        sessionStorage.setItem('tried', build);
        location.replace('./?v=' + build);
      }
    } catch (e) {}
    busy = false;
  };
  check();
  addEventListener('pageshow', check);
  document.addEventListener('visibilitychange', check);
  document.getElementById('hb').addEventListener('click', () => setTimeout(check, 300));
}
