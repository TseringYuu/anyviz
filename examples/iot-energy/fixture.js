/* Explicit synthetic observations. Their timestamps are seconds after 14:00:00 UTC. */
(() => {
  'use strict';
  const high = { id: 'AL-042', severity: 'critical', asset: 'East substation · TX-07', description: 'Transformer temperature above limit', value: 104, unit: '°C', threshold: 95, openedAt: 20 };
  const comms = { id: 'AL-018', severity: 'warning', asset: 'North substation · GW-02', description: 'Gateway packet loss above limit', value: 8, unit: '%', threshold: 5, openedAt: 20 };
  const east = (second, temperature, load, active = []) => ({ second, temperature, load, online: 23, total: 24, active });
  const packets = {
    10: east(10, 88, 17.8), 20: east(20, 104, 19.2, [high, comms]),
    30: east(20, 104, 19.2, [high, comms]), 40: east(10, 88, 17.8),
    60: east(60, 91, 17.9, [comms]), 70: east(70, 86, 17.5), 80: east(80, 84, 17.2)
  };
  const points = [
    { id: 'no-data', second: 0, label: 'No data' }, { id: 'clear', second: 10, label: 'Normal' },
    { id: 'critical', second: 20, label: 'Critical event' }, { id: 'stale', second: 50, label: 'Source stale' },
    { id: 'recovered', second: 60, label: 'Signal returns' }, { id: 'resolved', second: 80, label: 'All clear' }
  ];
  const fixture = { base: '2025-04-16T14:00:00Z', duration: 80, interval: 10, staleAfter: 20, packets, points, initial: 20, transformer: 'East substation · TX-07', temperatureLimit: 95 };
  if (typeof module !== 'undefined' && module.exports) module.exports = fixture;
  else window.AnyVizEnergyFixture = fixture;
})();
