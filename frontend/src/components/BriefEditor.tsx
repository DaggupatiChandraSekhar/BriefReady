
import { useState } from "react";
import { Save, CalendarDays, FileText } from "lucide-react";
import type { Brief } from "../types/analysis";

interface BriefEditorProps {
  brief: Brief;
  onSave?: (brief: Brief) => void;
}

type ArrayField =
  | "objectives"
  | "deliverables"
  | "constraints"
  | "responsibilities"
  | "acceptanceCriteria";

function BriefEditor({ brief, onSave }: BriefEditorProps) {
  const [draft, setDraft] = useState<Brief>(brief);
  const [saved, setSaved] = useState(false);

  function updateField(field: keyof Brief, value: string) {
    setDraft((prev) => {
      if (field === "deadline") {
        return { ...prev, deadline: value || null };
      }

      if (field === "projectOverview") {
        return { ...prev, projectOverview: value };
      }

      return prev;
    });

    setSaved(false);
  }

  function updateArrayField(field: ArrayField, value: string) {
    setDraft((prev) => ({
      ...prev,
      [field]: value.split("\n")
    }));

    setSaved(false);
  }

  const arrayFields: {
    key: ArrayField;
    label: string;
    description: string;
  }[] = [
    {
      key: "objectives",
      label: "Objectives",
      description: "What the project needs to achieve"
    },
    {
      key: "deliverables",
      label: "Deliverables",
      description: "What needs to be delivered"
    },
    {
      key: "constraints",
      label: "Constraints",
      description: "Limitations or project conditions"
    },
    {
      key: "responsibilities",
      label: "Responsibilities",
      description: "Who is responsible for each task"
    },
    {
      key: "acceptanceCriteria",
      label: "Acceptance Criteria",
      description: "How the final work will be evaluated"
    }
  ];

  function handleSave() {
    onSave?.(draft);
    setSaved(true);
  }

  return (
    <div className="brief-editor">
      <div className="brief-editor-heading">
        <div className="brief-editor-icon">
          <FileText size={21} />
        </div>

        <div>
          <h3>Edit Project Brief</h3>
          <p>Review and refine your structured project requirements.</p>
        </div>
      </div>

      <div className="brief-field">
        <label htmlFor="project-overview">
          Project Overview
        </label>

        <textarea
          id="project-overview"
          rows={4}
          value={draft.projectOverview}
          onChange={(e) =>
            updateField("projectOverview", e.target.value)
          }
          placeholder="Describe the project overview..."
        />
      </div>

      {arrayFields.map(({ key, label, description }) => (
        <div className="brief-field" key={key}>
          <label htmlFor={`brief-${key}`}>{label}</label>
          <span className="brief-field-description">
            {description}
          </span>

          <textarea
            id={`brief-${key}`}
            rows={4}
            value={draft[key].join("\n")}
            onChange={(e) =>
              updateArrayField(key, e.target.value)
            }
            placeholder="Enter one item per line"
          />
        </div>
      ))}

      <div className="brief-field">
        <label htmlFor="project-deadline">
          <CalendarDays size={16} />
          Project Deadline
        </label>

        <input
          id="project-deadline"
          type="text"
          value={draft.deadline ?? ""}
          onChange={(e) =>
            updateField("deadline", e.target.value)
          }
          placeholder="Enter project deadline"
        />
      </div>

      <div className="brief-save-row">
        <button
          type="button"
          className="brief-save-button"
          onClick={handleSave}
        >
          <Save size={17} />
          {saved ? "Saved successfully" : "Save Project Brief"}
        </button>
      </div>
    </div>
  );
}

export default BriefEditor;
