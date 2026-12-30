
export type FindingStatus =
  | "confirmed"
  | "unclear"
  | "missing";

export type Priority = "high" | "medium" | "low";

export interface Evidence {
  quote: string;
  start: number;
  end: number;
}

export interface Finding {
  id: string;
  status: FindingStatus;
  category: string;
  label: string;
  evidence: Evidence | null;
  reason: string;
  origin: string;
}

export interface Brief {
  projectOverview: string;
  objectives: string[];
  deliverables: string[];
  constraints: string[];
  deadline: string | null;
  responsibilities: string[];
  acceptanceCriteria: string[];
}

export interface ChecklistItem {
  id: string;
  group: string;
  text: string;
  sourceFindingIds: string[];
  checked: boolean;
}

export interface Question {
  id: string;
  text: string;
  priority: Priority;
  findingIds: string[];
}

export interface AnalysisResponse {
  analysisId: string;
  mode: "assisted" | "rules_only";
  projectType: string;
  findings: Finding[];
  brief: Brief;
  checklist: ChecklistItem[];
  questions: Question[];
  notice: string | null;
}

export interface AnalysisRequest {
  text: string;
  assisted: boolean;
}
