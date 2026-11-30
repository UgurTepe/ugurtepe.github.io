(() => {
    // GoatCounter records page views in the background for the private dashboard at
    // https://ugurtepe46.goatcounter.com (countries, devices, browsers, referrers).
    // It sets no cookies, and its numbers are never shown on the site: the footer
    // and download statistics use Abacus.
    const productionHosts = ['ugurtepe.de', 'www.ugurtepe.de', 'ugurtepe.github.io'];

    // Keep local previews out of the statistics.
    if (!productionHosts.includes(window.location.hostname)) return;

    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://gc.zgo.at/count.js';
    script.dataset.goatcounter = 'https://ugurtepe46.goatcounter.com/count';
    document.head.append(script);
})();
