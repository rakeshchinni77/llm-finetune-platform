import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom"

import Login from "./pages/Login"
import Register from "./pages/Register"
import Dashboard from "./pages/Dashboard"
import UploadDataset from "./pages/UploadDataset"
import CreateJob from "./pages/CreateJob"
import JobMonitoring from "./pages/JobMonitoring"
import ModelsPage from "./pages/ModelsPage"

function App() {
  return (
    <BrowserRouter>

      <Routes>

        <Route path="/" element={<Navigate to="/register" />} />

        <Route path="/login" element={<Login />} />

        <Route path="/register" element={<Register />} />

        <Route path="/dashboard" element={<Dashboard />} />

        <Route path="/datasets" element={<UploadDataset />} />

        <Route path="/jobs" element={<CreateJob />} />

        <Route path="/jobs/monitor" element={<JobMonitoring />} />

        <Route path="/models" element={<ModelsPage />} />

      </Routes>

    </BrowserRouter>
  )
}

export default App