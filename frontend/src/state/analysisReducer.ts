
import type {
  AnalysisResponse,
  ChecklistItem,
  Brief
} from "../types/analysis";

export interface AnalysisState {
  result: AnalysisResponse | null;
  originalText: string;
  loading: boolean;
  error: string | null;
}

export type AnalysisAction =
  | { type: "START"; text: string }
  | { type: "SUCCESS"; result: AnalysisResponse }
  | { type: "ERROR"; message: string }
  | { type: "RESET" }
  | { type: "UPDATE_FULL_BRIEF"; brief: Brief }
  | { type: "UPDATE_BRIEF"; field: string; value: string }
  | { type: "TOGGLE_CHECKLIST"; id: string }
  | { type: "EDIT_CHECKLIST"; id: string; text: string }
  | { type: "ADD_CHECKLIST"; item: ChecklistItem }
  | { type: "DELETE_CHECKLIST"; id: string };

export const initialState: AnalysisState = {
  result: null,
  originalText: "",
  loading: false,
  error: null
};

export function analysisReducer(
  state: AnalysisState,
  action: AnalysisAction
): AnalysisState {
  switch (action.type) {

    case "RESET":
      return initialState;

    case "START":
      return {
        ...state,
        originalText: action.text,
        loading: true,
        error: null
      };

    case "SUCCESS":
      return {
        ...state,
        result: action.result,
        loading: false,
        error: null
      };

    case "ERROR":
      return {
        ...state,
        loading: false,
        error: action.message
      };

    case "UPDATE_FULL_BRIEF":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          brief: action.brief
        }
      };

    case "UPDATE_BRIEF":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          brief: {
            ...state.result.brief,
            [action.field]: action.value
          }
        }
      };

    case "TOGGLE_CHECKLIST":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          checklist: state.result.checklist.map(item =>
            item.id === action.id
              ? { ...item, checked: !item.checked }
              : item
          )
        }
      };

    case "EDIT_CHECKLIST":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          checklist: state.result.checklist.map(item =>
            item.id === action.id
              ? { ...item, text: action.text }
              : item
          )
        }
      };

    case "ADD_CHECKLIST":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          checklist: [
            ...state.result.checklist,
            action.item
          ]
        }
      };

    case "DELETE_CHECKLIST":
      if (!state.result) return state;

      return {
        ...state,
        result: {
          ...state.result,
          checklist: state.result.checklist.filter(
            item => item.id !== action.id
          )
        }
      };

    default:
      return state;
  }
}
