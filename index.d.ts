export interface AnyvizTheme {
  name: string;
  version: string;
  description: string;
  color: Record<string, unknown>;
  typography: Record<string, unknown>;
  layout: Record<string, unknown>;
  [key: string]: unknown;
}

export interface AnyvizPackage {
  root: string;
  skillRoot: string;
  version: string;
  skillPath: string;
  resolve: (subpath: string) => string;
  guides: {
    pageDesignLoop: string;
    operatingReport: string;
    monitoringWallboard: string;
    digitalTwin: string;
    wallboardSvgMaterials: string;
    deliveryExamples: string;
    chartSelection: string;
    colorGuide: string;
    academicPublication: string;
    consistencyRules: string;
    customizationGuide: string;
    legendLayout: string;
    accessibility: string;
  };
  defaultTheme: () => AnyvizTheme;
  digitalTwinSpec: () => Record<string, unknown>;
  themes: {
    modern: () => AnyvizTheme;
    analytics: () => AnyvizTheme;
    dashboard: () => AnyvizTheme;
    academic: () => AnyvizTheme;
  };
}

declare const anyviz: AnyvizPackage;
export = anyviz;
