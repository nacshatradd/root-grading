import axios from "axios";
import type { Scan, ScanListResponse, CameraStatus, HealthStatus } from "./types";

const api = axios.create({ baseURL: "/api" });

export const healthApi = {
  check: () => api.get<HealthStatus>("/health").then((r) => r.data),
};

export const diagnosticsApi = {
  analyze: (file: File, probDepthCm?: number, locationLabel?: string) => {
    const form = new FormData();
    form.append("file", file);
    if (probDepthCm !== undefined) form.append("probe_depth_cm", String(probDepthCm));
    if (locationLabel) form.append("location_label", locationLabel);
    return api.post<Scan>("/diagnostics/analyze", form).then((r) => r.data);
  },
};

export const scansApi = {
  list: (skip = 0, limit = 20, severity?: string) =>
    api
      .get<ScanListResponse>("/scans/", { params: { skip, limit, severity } })
      .then((r) => r.data),

  get: (id: number) => api.get<Scan>(`/scans/${id}`).then((r) => r.data),

  delete: (id: number) => api.delete(`/scans/${id}`).then((r) => r.data),
};

export const cameraApi = {
  status: () => api.get<CameraStatus>("/camera/status").then((r) => r.data),

  capture: (depthCm = 0, locationLabel = "probe") =>
    api
      .post<Scan>("/camera/capture", null, {
        params: { probe_depth_cm: depthCm, location_label: locationLabel },
      })
      .then((r) => r.data),

  streamUrl: () => "/api/camera/stream",
};
