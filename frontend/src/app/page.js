"use client";

import { useEffect, useState, useCallback } from "react";
import api from "../../lib/api";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
} from "recharts";

export default function Home() {
  const [data, setData] = useState([]);
  const [prediction, setPrediction] = useState(null);

  const loadData = useCallback(async () => {
    try {
      const res = await api.get("/sensor-data");
      setData(res.data);
    } catch (e) {
      console.error("Erro ao carregar dados:", e);
    }
  }, []);

  async function simulate() {
    await api.post("/simulate");
    loadData();
  }

  async function predict() {
    const res = await api.get("/predict");
    setPrediction(res.data);
  }

  useEffect(() => {
    loadData();
    const interval = setInterval(loadData, 10000);
    return () => clearInterval(interval);
  }, [loadData]);

  return (
    <main className="p-8 min-h-screen">
      <h1 className="text-4xl font-black mb-8 text-emerald-400 tracking-tight">
        ECOPREDICTOR
      </h1>

      <div className="flex gap-4 mb-8">
        <button 
          onClick={simulate} 
          className="bg-emerald-600 hover:bg-emerald-500 text-white px-6 py-3 rounded-xl font-bold transition-all"
        >
          Simular Sensor
        </button>
        <button 
          onClick={predict} 
          className="bg-blue-600 hover:bg-blue-500 text-white px-6 py-3 rounded-xl font-bold transition-all"
        >
          Prever Irrigação
        </button>
      </div>

      {prediction && (
        <div className="mb-8 p-6 bg-gray-900 border border-gray-700 rounded-2xl">
          <h2 className="text-xl text-gray-300">
            Irrigação necessária: {" "}
            <span className="text-emerald-400 font-black text-2xl">
              {prediction.irrigation_needed ? "SIM" : "NÃO"}
            </span>
          </h2>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        
        {/* Gráfico de Umidade */}
        <div className="bg-gray-900 p-6 rounded-2xl border border-gray-700">
          <h2 className="mb-6 text-lg font-bold text-gray-100">Umidade do Solo</h2>
          <div style={{ width: '100%', height: 250 }}>
            <ResponsiveContainer>
              <LineChart data={data}>
                <CartesianGrid stroke="#374151" strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="id" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" fontSize={12} />
                <Tooltip 
                  contentStyle={{ backgroundColor: "#1f2937", border: "none", borderRadius: "12px" }} 
                />
                <Line 
                  type="monotone" 
                  dataKey="soil_moisture" 
                  stroke="#10b981" 
                  strokeWidth={4} 
                  dot={{ r: 4 }} 
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Gráfico de Temperatura */}
        <div className="bg-gray-900 p-6 rounded-2xl border border-gray-700">
          <h2 className="mb-6 text-lg font-bold text-gray-100">Temperatura</h2>
          <div style={{ width: '100%', height: 250 }}>
            <ResponsiveContainer>
              <LineChart data={data}>
                <CartesianGrid stroke="#374151" strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="id" stroke="#6b7280" fontSize={12} />
                <YAxis stroke="#6b7280" fontSize={12} />
                <Tooltip 
                  contentStyle={{ backgroundColor: "#1f2937", border: "none", borderRadius: "12px" }} 
                />
                <Line 
                  type="monotone" 
                  dataKey="temperature" 
                  stroke="#ef4444" 
                  strokeWidth={4} 
                  dot={{ r: 4 }} 
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

      </div>
    </main>
  );
}