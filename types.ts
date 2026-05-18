export interface PredictionItem {
  label: string;
  confidence: number;
}

export interface DiagnosticResult {
  id: number;
  scan_id: number;
  top_label: string;
  top_confidence: number;
  all_predictions: PredictionItem[];
  severity: "healthy" | "low" | "medium" | "high";
  recommendation: string;
  created_at: string;
}

export interface Scan {
  id: number;
  image_path: string;
  probe_depth_cm: number | null;
  location_label: string | null;
  created_at: string;
  result: DiagnosticResult | null;
}

export interface ScanListResponse {
  total: number;
  items: Scan[];
}

export interface CameraStatus {
  available: boolean;
  index: number;
  resolution: string | null;
  message: string;
}

export interface HealthStatus {
  status: string;
  model_loaded: boolean;
  database: string;
  version: string;
}
