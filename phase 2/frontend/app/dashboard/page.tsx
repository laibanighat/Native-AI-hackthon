/**
 * Dashboard Page (Protected - requires authentication)
 *
 * User Stories:
 * - US1/US2: Landing page after successful signup/signin
 * - US6: Signout functionality
 *
 * Features:
 * - Display authenticated user's tasks (calls API with JWT)
 * - Create new tasks
 * - Toggle task completion status
 * - Delete tasks
 * - Sign out button (clears JWT and redirects to signin)
 */

"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { getCurrentUser, logout, isAuthenticated } from "@/lib/auth";
import { apiClient, clearToken } from "@/lib/api-client";

interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<{ id: string; email: string } | null>(null);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [newTaskTitle, setNewTaskTitle] = useState("");
  const [error, setError] = useState<string | null>(null);

  /**
   * Initialize: Check authentication and load user data
   */
  useEffect(() => {
    const initializeDashboard = async () => {
      setIsLoading(true);

      // Check if user is authenticated
      if (!isAuthenticated()) {
        router.push("/auth/signin");
        return;
      }

      const currentUser = getCurrentUser();
      if (!currentUser) {
        router.push("/auth/signin");
        return;
      }

      setUser(currentUser);

      // Load user's tasks from API
      try {
        const response = await apiClient.get<Task[]>(
          `/${currentUser.id}/tasks`
        );
        setTasks(response.data);
      } catch (err) {
        setError("Failed to load tasks");
        console.error("Failed to load tasks:", err);
      } finally {
        setIsLoading(false);
      }
    };

    initializeDashboard();
  }, [router]);

  /**
   * Handle signout
   * Requirement: T062 - Add "Sign Out" button to frontend dashboard
   * Requirement: T063 - Implement signout handler that clears JWT from storage
   * Requirement: T064 - Implement redirect to login page after signout
   */
  const handleSignout = async () => {
    await logout();
    clearToken();
    router.push("/auth/signin");
  };

  /**
   * Handle create task
   */
  const handleCreateTask = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!user || !newTaskTitle.trim()) {
      return;
    }

    try {
      const response = await apiClient.post<Task>(`/${user.id}/tasks`, {
        title: newTaskTitle,
        description: "",
      });

      setTasks([response.data, ...tasks]);
      setNewTaskTitle("");
    } catch (err) {
      setError("Failed to create task");
      console.error("Failed to create task:", err);
    }
  };

  /**
   * Handle toggle task completion
   */
  const handleToggleTask = async (taskId: string) => {
    if (!user) return;

    try {
      const task = tasks.find((t) => t.id === taskId);
      if (!task) return;

      const response = await apiClient.patch<Task>(
        `/${user.id}/tasks/${taskId}/toggle`,
        {}
      );

      setTasks(
        tasks.map((t) => (t.id === taskId ? response.data : t))
      );
    } catch (err) {
      setError("Failed to update task");
      console.error("Failed to update task:", err);
    }
  };

  /**
   * Handle delete task
   */
  const handleDeleteTask = async (taskId: string) => {
    if (!user) return;

    try {
      await apiClient.delete(`/${user.id}/tasks/${taskId}`);
      setTasks(tasks.filter((t) => t.id !== taskId));
    } catch (err) {
      setError("Failed to delete task");
      console.error("Failed to delete task:", err);
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p>Loading...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
            {user && (
              <p className="text-sm text-gray-600 mt-1">
                Logged in as: <strong>{user.email}</strong>
              </p>
            )}
          </div>

          {/* Requirement: T062 - Add "Sign Out" button to frontend dashboard */}
          <button
            onClick={handleSignout}
            className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
          >
            Sign Out
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        {error && (
          <div className="rounded-md bg-red-50 p-4 mb-6">
            <p className="text-sm font-medium text-red-800">{error}</p>
          </div>
        )}

        {/* Create Task Form */}
        <div className="bg-white shadow rounded-lg p-6 mb-6">
          <h2 className="text-lg font-medium text-gray-900 mb-4">
            Create New Task
          </h2>
          <form onSubmit={handleCreateTask} className="flex gap-2">
            <input
              type="text"
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              placeholder="Enter task title..."
              className="flex-1 px-4 py-2 border border-gray-300 rounded-md text-gray-900 placeholder-gray-500 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
            />
            <button
              type="submit"
              className="px-6 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Add Task
            </button>
          </form>
        </div>

        {/* Tasks List */}
        <div className="bg-white shadow rounded-lg overflow-hidden">
          {tasks.length === 0 ? (
            <div className="px-6 py-12 text-center">
              <p className="text-gray-500">No tasks yet. Create one above!</p>
            </div>
          ) : (
            <ul className="divide-y divide-gray-200">
              {tasks.map((task) => (
                <li
                  key={task.id}
                  className="px-6 py-4 flex items-center justify-between hover:bg-gray-50"
                >
                  <div className="flex items-center flex-1">
                    <input
                      type="checkbox"
                      checked={task.completed}
                      onChange={() => handleToggleTask(task.id)}
                      className="w-4 h-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500"
                    />
                    <div className="ml-4 flex-1">
                      <p
                        className={`text-sm font-medium ${
                          task.completed
                            ? "text-gray-500 line-through"
                            : "text-gray-900"
                        }`}
                      >
                        {task.title}
                      </p>
                      {task.description && (
                        <p className="text-sm text-gray-600 mt-1">
                          {task.description}
                        </p>
                      )}
                    </div>
                  </div>

                  <button
                    onClick={() => handleDeleteTask(task.id)}
                    className="ml-4 px-3 py-1 text-sm text-red-600 hover:text-red-900 focus:outline-none"
                  >
                    Delete
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      </main>
    </div>
  );
}
