
import {
  Activity,
  FileText,
  ListChecks,
  MessageCircleQuestion,
  Search,
  ShieldCheck
} from "lucide-react";

import type {
  AnalysisResponse,
  Brief
} from "../types/analysis";

import type { AnalysisAction } from "../state/analysisReducer";

import FindingCard from "./FindingCard";
import BriefEditor from "./BriefEditor";
import { Checklist } from "./Checklist";
import Questions from "./Questions";

interface AnalysisResultsProps {
  result: AnalysisResponse;
  originalText: string;
  activeTab: string;
  setActiveTab: (tab: string) => void;
  dispatch: React.Dispatch<AnalysisAction>;
}

export default function AnalysisResults({
  result,
  originalText,
  activeTab,
  setActiveTab,
  dispatch
}: AnalysisResultsProps) {
  const confirmedCount = result.findings.filter(
    finding => finding.status === "confirmed"
  ).length;

  const unclearCount = result.findings.filter(
    finding => finding.status === "unclear"
  ).length;

  const missingCount = result.findings.filter(
    finding => finding.status === "missing"
  ).length;

  function saveBrief(brief: Brief) {
    dispatch({
      type: "UPDATE_FULL_BRIEF",
      brief
    });
  }

  const tabs = [
    {
      id: "findings",
      label: "Findings",
      icon: Search
    },
    {
      id: "brief",
      label: "Project brief",
      icon: FileText
    },
    {
      id: "checklist",
      label: "Checklist",
      icon: ListChecks
    },
    {
      id: "questions",
      label: "Questions",
      icon: MessageCircleQuestion
    }
  ];

  return (
    <section className="analysis-results">

      <div className="results-heading">
        <div>
          <span className="analysis-eyebrow">
            <ShieldCheck size={15} />
            ANALYSIS COMPLETE
          </span>

          <h2>Your analysis results</h2>

          <p>
            Review the findings and refine your project brief.
          </p>
        </div>

        <span className="results-mode">
          <Activity size={15} />
          {result.mode === "assisted" ? "AI assisted" : "Rules based"}
        </span>
      </div>

      {result.notice && (
        <div className="results-notice">
          {result.notice}
        </div>
      )}

      <div className="results-summary-grid">

        <article className="results-summary-card">
          <span className="summary-card-icon confirmed">
            <ShieldCheck size={20} />
          </span>
          <div>
            <strong>{confirmedCount}</strong>
            <span>Confirmed</span>
          </div>
        </article>

        <article className="results-summary-card">
          <span className="summary-card-icon unclear">
            <Search size={20} />
          </span>
          <div>
            <strong>{unclearCount}</strong>
            <span>Needs clarification</span>
          </div>
        </article>

        <article className="results-summary-card">
          <span className="summary-card-icon missing">
            <MessageCircleQuestion size={20} />
          </span>
          <div>
            <strong>{missingCount}</strong>
            <span>Missing details</span>
          </div>
        </article>

        <article className="results-summary-card">
          <span className="summary-card-icon checklist">
            <ListChecks size={20} />
          </span>
          <div>
            <strong>{result.checklist.length}</strong>
            <span>Checklist items</span>
          </div>
        </article>

      </div>

      <div className="results-tabs">
        {tabs.map(tab => {
          const Icon = tab.icon;

          return (
            <button
              key={tab.id}
              type="button"
              className={`results-tab ${
                activeTab === tab.id ? "active" : ""
              }`}
              onClick={() => setActiveTab(tab.id)}
            >
              <Icon size={17} />
              {tab.label}
            </button>
          );
        })}
      </div>

      <div className="results-panel">

        {activeTab === "findings" && (
          <div className="findings-panel">
            <div className="editor-heading">
              <div>
                <h3>Requirement findings</h3>
                <p>
                  Review what is clear, unclear and missing
                  from the client's request.
                </p>
              </div>
            </div>

            {result.findings.length === 0 ? (
              <p>No findings were returned for this request.</p>
            ) : (
              <div className="findings-list">
                {result.findings.map(finding => (
                  <FindingCard
                    key={finding.id}
                    finding={finding}
                    originalText={originalText}
                  />
                ))}
              </div>
            )}
          </div>
        )}

        {activeTab === "brief" && (
          <BriefEditor
            brief={result.brief}
            onSave={saveBrief}
          />
        )}

        {activeTab === "checklist" && (
          <Checklist
            items={result.checklist}
            dispatch={dispatch}
          />
        )}

        {activeTab === "questions" && (
          <Questions questions={result.questions} />
        )}

      </div>

    </section>
  );
}
