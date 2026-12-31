
import { useState } from "react";
import { Plus, Trash2 } from "lucide-react";
import type { ChecklistItem } from "../types/analysis";
import type { AnalysisAction } from "../state/analysisReducer";

interface Props {
  items: ChecklistItem[];
  dispatch: React.Dispatch<AnalysisAction>;
}

export function Checklist({
  items,
  dispatch
}: Props) {
  const [newItem, setNewItem] = useState("");

  function addItem() {
    if (!newItem.trim()) return;

    dispatch({
      type: "ADD_CHECKLIST",
      item: {
        id: crypto.randomUUID(),
        group: "Decisions",
        text: newItem.trim(),
        sourceFindingIds: [],
        checked: false
      }
    });

    setNewItem("");
  }

  return (
    <div className="editor-content">
      <h3>Deliverables checklist</h3>

      <div className="checklist-progress">
        {items.filter(item => item.checked).length}
        {" / "}
        {items.length} completed
      </div>

      {items.map(item => (
        <div className="checklist-item" key={item.id}>
          <input
            type="checkbox"
            checked={item.checked}
            onChange={() =>
              dispatch({
                type: "TOGGLE_CHECKLIST",
                id: item.id
              })
            }
          />

          <div className="checklist-text">
            <span>{item.group}</span>

            <input
              value={item.text}
              onChange={e =>
                dispatch({
                  type: "EDIT_CHECKLIST",
                  id: item.id,
                  text: e.target.value
                })
              }
              aria-label="Edit checklist item"
            />
          </div>

          <button
            className="icon-button"
            aria-label="Delete checklist item"
            onClick={() =>
              dispatch({
                type: "DELETE_CHECKLIST",
                id: item.id
              })
            }
          >
            <Trash2 size={17} />
          </button>
        </div>
      ))}

      <div className="add-item">
        <input
          value={newItem}
          onChange={e => setNewItem(e.target.value)}
          placeholder="Add a deliverable..."
        />

        <button
          className="primary-button"
          onClick={addItem}
        >
          <Plus size={16} />
          Add
        </button>
      </div>
    </div>
  );
}
