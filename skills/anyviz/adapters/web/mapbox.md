# Mapbox GL JS Adapter

## Use
Interactive Web maps, custom basemaps, large vector tiles.

## Mapping

### Basemap
```javascript
// Light theme (data overlay)
map.setStyle('mapbox://styles/mapbox/light-v11');

// Or custom light basemap
const customStyle = {
  version: 8,
  sources: { /* ... */ },
  layers: [
    // Land: #F5F5F5 | Water: #E8F4FD | Roads: hidden or ultra-light
  ]
};
```

### Palette
```javascript
// Choropleth: sequential Blues
const stops = [
  [minValue, '#F7FBFF'],
  [medianValue, '#6BAED6'],
  [maxValue, '#08306B']
];

map.addLayer({
  id: 'choropleth-fill',
  type: 'fill',
  paint: {
    'fill-color': [
      'interpolate', ['linear'],
      ['get', 'value'],
      ...stops.flat()
    ],
    'fill-opacity': 0.8,
    'fill-outline-color': '#FFFFFF'  // white border
  }
});
```

### Bubbles
```javascript
map.addLayer({
  id: 'bubbles',
  type: 'circle',
  paint: {
    'circle-radius': [
      'interpolate', ['linear'],
      ['get', 'value'],
      minValue, 4,           // min radius
      maxValue, 40           // max radius
    ],
    'circle-color': '#4269d0',
    'circle-opacity': 0.7,
    'circle-stroke-color': '#FFFFFF',
    'circle-stroke-width': 1
  }
});
```

### Labels
```javascript
// Light labels; focus on data; ONLY essential names at large scale
map.setLayoutProperty('place-label', 'text-size', [
  'interpolate', ['linear'], ['zoom'],
  0, 10,
  10, 12
]);
```

## Defaults
- Fit data bounds via `fitBounds` (padding `50px`).
- Projection: Mercator default; Albers for China.
- ONLY essential zoom controls; wheel + drag on.
- Prefer local basemap/boundaries; remote fail -> tile-free layer + table fallback.
