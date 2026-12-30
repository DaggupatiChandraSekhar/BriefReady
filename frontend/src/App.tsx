
import { useReducer, useState } from "react";
import {
  ArrowLeft,
  FileText,
  Sparkles,
  Activity,
  ShieldCheck
} from "lucide-react";

import {
  initialState,
  analysisReducer
} from "./state/analysisReducer";

import { analyzeRequest } from "./api/analysis";

import Layout from "./components/Layout";
import LandingPage from "./components/LandingPage";
import RequestInput from "./components/RequestInput";
import AnalysisResults from "./components/AnalysisResults";

type Page = "home" | "app";

function App() {
  const [page, setPage] = useState<Page>("home");

  const [state, dispatch] = useReducer(
    analysisReducer,
    initialState
  );

  const [activeTab, setActiveTab] = useState("findings");

  async function handleAnalyze(text: string, assisted: boolean) {
    dispatch({
      type: "START",
      text
    });

    try {
      const result = await analyzeRequest({
        text,
        assisted
      });

      dispatch({
        type: "SUCCESS",
        result
      });

      setActiveTab("findings");
    } catch (error) {
      dispatch({
        type: "ERROR",
        message:
          error instanceof Error
            ? error.message
            : "Analysis failed. Please try again."
      });
    }
  }

  return (
    <Layout page={page} onNavigate={setPage}>
      {page === "home" ? (
        <LandingPage onLaunch={() => setPage("app")} />
      ) : (
        <main className="analysis-workspace redesigned-analysis">
          <header className="simple-workspace-header">
            <button
              className="simple-workspace-brand"
              onClick={() => setPage("home")}
            >
              <span className="simple-brand-icon">
                <FileText size={21} />
              </span>

              <span>
                BriefReady<span className="simple-brand-ai">AI</span>
                <small>WORKSPACE</small>
              </span>
            </button>

            <button
              className="simple-back-button"
              onClick={() => setPage("home")}
            >
              <ArrowLeft size={16} />
              Back to website
            </button>
          </header>

          <div className="redesigned-analysis-content">
            <section className="redesigned-analysis-intro">
              <div className="redesigned-eyebrow">
                <Sparkles size={15} />
                SMARTER PROJECT PLANNING
              </div>

              <h1>Request Analysis</h1>

              <p>
                Turn your client's request into clear requirements,
                useful questions and a structured project brief.
              </p>
            </section>

            <section className="redesigned-request-section">
              <div className="redesigned-card-heading">
                <div className="redesigned-card-icon">
                  <FileText size={21} />
                </div>

                <div>
                  <h2>Start with your project request</h2>
                  <p>
                    Paste the client's message or describe your project below.
                  </p>
                </div>
              </div>

              <RequestInput
                onAnalyze={handleAnalyze}
                loading={state.loading}
                initialText={state.originalText}
              />

              {state.error && (
                <div className="error-message" role="alert">
                  {state.error}
                </div>
              )}
            </section>

            {state.result && (
              <AnalysisResults
                result={state.result}
                originalText={state.originalText}
                activeTab={activeTab}
                setActiveTab={setActiveTab}
                dispatch={dispatch}
              />
            )}

            {!state.result && (
              <section className="redesigned-benefits">
                <div className="redesigned-benefit">
                  <span>
                    <FileText size={19} />
                  </span>

                  <div>
                    <strong>Understand the request</strong>
                    <p>Identify the client's main expectations.</p>
                  </div>
                </div>

                <div className="redesigned-benefit">
                  <span>
                    <Activity size={19} />
                  </span>

                  <div>
                    <strong>Find missing details</strong>
                    <p>Discover unclear or incomplete requirements.</p>
                  </div>
                </div>

                <div className="redesigned-benefit">
                  <span>
                    <ShieldCheck size={19} />
                  </span>

                  <div>
                    <strong>Build with confidence</strong>
                    <p>Prepare a more structured project brief.</p>
                  </div>
                </div>
              </section>
            )}
          </div>
        </main>
      )}
    </Layout>
  );
}

export default App;
