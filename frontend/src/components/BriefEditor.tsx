
import { useState } from "react";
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

  function updateField(
    field: keyof Brief,
    value: string
  ): void {
    setDraft((prev) => {
      if (field === "deadline") {
        return { ...prev, deadline: value || null };
      }

      if (field === "projectOverview") {
        return { ...prev, projectOverview: value };
      }

      return prev;
    });
  }

  function updateArrayField(
    field: ArrayField,
    value: string
  ): void {
    setDraft((prev) => ({
      ...prev,
      [field]: value.split("\n")
    }));
  }

  const arrayFields: {
    key: ArrayField;
    label: string;
  }[] = [
    { key: "objectives", label: "Objectives" },
    { key: "deliverables", label: "Deliverables" },
    { key: "constraints", label: "Constraints" },
    { key: "responsibilities", label: "Responsibilities" },
    { key: "acceptanceCriteria", label: "Acceptance Criteria" }
  ];

  return (
    <div className="space-y-5 rounded-xl border p-5">

      <h2 className="text-xl font-semibold">
        Edit Project Brief
      </h2>

      <div>
        <label className="mb-2 block font-medium">
          Project Overview
        </label>

        <textarea
          className="w-full rounded-lg border p-3"
          rows={4}
          value={draft.projectOverview}
          onChange={(e) =>
            updateField("projectOverview", e.target.value)
          }
        />
      </div>

      {arrayFields.map(({ key, label }) => (
        <div key={key}>
          <label className="mb-2 block font-medium">
            {label}
          </label>

          <textarea
            className="w-full rounded-lg border p-3"
            rows={4}
            value={draft[key].join("\n")}
            onChange={(e) =>
              updateArrayField(key, e.target.value)
            }
            placeholder="Enter one item per line"
          />
        </div>
      ))}

      <div>
        <label className="mb-2 block font-medium">
          Deadline
        </label>

        <input
          type="text"
          className="w-full rounded-lg border p-3"
          value={draft.deadline ?? ""}
          onChange={(e) =>
            updateField("deadline", e.target.value)
          }
          placeholder="Enter project deadline"
        />
      </div>

      <button
        type="button"
        onClick={() => onSave?.(draft)}
        className="rounded-lg bg-blue-600 px-5 py-2 text-white hover:bg-blue-700"
      >
        Save Brief
      </button>

    </div>
  );
}

export default BriefEditor;
