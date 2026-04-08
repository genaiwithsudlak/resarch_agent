import { ApiError } from '../types/chat';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function apiFetch(endpoint: string, options?: RequestInit) {
  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      headers: {
        'Content-Type': 'application/json',
        ...options?.headers,
      },
      ...options,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `API error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('API error:', error);
    throw error;
  }
}

export async function sendMessage(
  content: string,
  maxIterations: number = 10
) {
  return apiFetch('/api/v1/query', {
    method: 'POST',
    body: JSON.stringify({
      query: content,
      max_iterations: maxIterations,
    }),
  });
}

export async function uploadDocument(filePath: string) {
  return apiFetch('/api/v1/upload', {
    method: 'POST',
    body: JSON.stringify({ file_path: filePath }),
  });
}

export async function getHistory() {
  return apiFetch('/api/v1/history');
}

export async function getNotes() {
  return apiFetch('/api/v1/notes');
}

export async function checkHealth() {
  return apiFetch('/api/v1/health');
}
