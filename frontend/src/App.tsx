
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
import AuthPage from "./components/AuthPage";

import Dashboard, {
  type WorkspaceUser
} from "./components/dashboard";

import RequestInput from "./components/RequestInput";
import AnalysisResults from "./components/AnalysisResults";

type Page =
  | "home"
  | "auth"
  | "app"
  | "dashboard"
  | "analysis"
  | "history"
  | "settings";

function App() {
  const [page, setPage] = useState<Page>("home");

  const [user, setUser] = useState<WorkspaceUser | null>(null);

  const [state, dispatch] = useReducer(
    analysisReducer,
    initialState
  );

  const [activeTab, setActiveTab] = useState("findings");

  // ANALYSE REQUEST
  async function handleAnalyze(
    text: string,
    assisted: boolean
  ) {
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

  // LOGOUT
  function handleLogout() {
    setUser(null);

    dispatch({
      type: "RESET"
    });

    setActiveTab("findings");
    setPage("home");
  }

  // LOGIN / SIGNUP SUCCESS
  function handleAuthenticated(authUser: WorkspaceUser) {
    setUser(authUser);
    setPage("dashboard");
  }

  // AUTH PAGE
  if (page === "auth") {
    return (
      <AuthPage
        onAuthenticated={handleAuthenticated}
        onBack={() => setPage("home")}
      />
    );
  }

  // HOME PAGE
  if (page === "home") {
    return (
      <Layout
        page="home"
        onNavigate={(nextPage) => setPage(nextPage)}
      >
        <LandingPage
          onLaunch={() => setPage("auth")}
        />
      </Layout>
    );
  }

  // PROTECT WORKSPACE FROM EMPTY USER STATE
  if (!user) {
    return (
      <AuthPage
        onAuthenticated={handleAuthenticated}
        onBack={() => setPage("home")}
      />
    );
  }

  // DASHBOARD / HISTORY / SETTINGS / ANALYSIS
  return (
    <Dashboard
      user={user}
      page={page}
      onNavigate={setPage}
      onLogout={handleLogout}
    >

      {/* ANALYSE REQUEST PAGE */}
      {page === "analysis" && (
        <div className="br-analysis-content">

          <div className="br-analysis-heading">

            <button
              className="br-analysis-back"
              onClick={() => setPage("dashboard")}
            >
              <ArrowLeft size={16} />
              Back to Dashboard
            </button>

            <div className="br-analysis-eyebrow">
              <Sparkles size={15} />
              SMARTER PROJECT PLANNING
            </div>

            <h1>Analyse a Request</h1>

            <p>
              Turn your client's request into clear requirements,
              useful questions and a structured project brief.
            </p>

          </div>

          {/* REQUEST INPUT */}
          <section className="br-analysis-request-card">

            <div className="br-analysis-card-heading">

              <span>
                <FileText size={21} />
              </span>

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

          {/* ANALYSIS RESULTS */}
          {state.result && (
          <div className="redesigned-analysis">
            <AnalysisResults
              result={state.result}
              originalText={state.originalText}
              activeTab={activeTab}
              setActiveTab={setActiveTab}
              dispatch={dispatch}
            />
          </div>
        )}

          {/* BENEFITS */}
          {!state.result && (
            <section className="br-analysis-benefits">

              <div>
                <span>
                  <FileText size={19} />
                </span>

                <strong>Understand the request</strong>

                <p>
                  Identify the client's main expectations.
                </p>
              </div>

              <div>
                <span>
                  <Activity size={19} />
                </span>

                <strong>Find missing details</strong>

                <p>
                  Discover unclear or incomplete requirements.
                </p>
              </div>

              <div>
                <span>
                  <ShieldCheck size={19} />
                </span>

                <strong>Build with confidence</strong>

                <p>
                  Prepare a more structured project brief.
                </p>
              </div>

            </section>
          )}

        </div>
      )}

    </Dashboard>
  );
}

export default App;
