import { useEffect, useState } from 'react';
import axios from 'axios';

interface Assignee {
    name: string;
    initials: string;
}

interface Alert {
    alert_id: string;
    customer_name: string;
    customer_cif: string;
    alert_type: string;
    amount: number;
    currency: string;
    risk_score: number;
    risk_level: string;
    assigned_to: Assignee;
    status: string;
    last_updated: string;
    investigation_summary?: string;
}

interface KPIs {
    total_alerts: number;
    high_risk: number;
    pending_review: number;
    closed_today: number;
}

export default function AlertDashboard() {
    const [alerts, setAlerts] = useState<Alert[]>([]);
    const [kpis, setKpis] = useState<KPIs>({
        total_alerts: 0,
        high_risk: 0,
        pending_review: 0,
        closed_today: 0
    });

    useEffect(() => {
        // 1. Fetch initial data (KPIs + initial alerts list)
        axios.get('http://localhost:8000/api/v1/alerts')
             .then(res => {
                 setAlerts(res.data.alerts);
                 setKpis(res.data.kpis);
             })
             .catch(err => console.error(err));

        // 2. Open an SSE connection for real-time streaming updates
        const eventSource = new EventSource('http://localhost:8000/api/stream');

        eventSource.onmessage = (event) => {
            try {
                const newAlert: Alert = JSON.parse(event.data);
                
                // Add new alert to the top of the list
                setAlerts((prevAlerts) => [newAlert, ...prevAlerts]);
                
                // Update KPIs dynamically based on the new incoming alert
                setKpis((prevKpis) => ({
                    ...prevKpis,
                    total_alerts: prevKpis.total_alerts + 1,
                    high_risk: newAlert.risk_level === 'High' ? prevKpis.high_risk + 1 : prevKpis.high_risk
                }));
            } catch (err) {
                console.error("Error parsing streaming data:", err);
            }
        };

        eventSource.onerror = (err) => {
            console.error("SSE connection error:", err);
            // eventSource will attempt to reconnect automatically
        };

        // Cleanup on unmount
        return () => {
            eventSource.close();
        };
    }, []);

    return (
        <div className="p-8 max-w-7xl mx-auto text-gray-800">
            <h1 className="text-3xl font-bold mb-6 text-gray-900">AML — Transaction Monitoring</h1>
            
            {/* KPIs row */}
            <div className="grid grid-cols-4 gap-4 mb-8">
                <div className="bg-white p-4 shadow rounded-lg border border-gray-200">
                    <p className="text-sm text-gray-500 font-medium">Total Alerts</p>
                    <p className="text-2xl font-bold">{kpis.total_alerts.toLocaleString()}</p>
                </div>
                <div className="bg-white p-4 shadow rounded-lg border border-red-200">
                    <p className="text-sm text-red-500 font-medium">High Risk</p>
                    <p className="text-2xl font-bold text-red-600">{kpis.high_risk}</p>
                </div>
                <div className="bg-white p-4 shadow rounded-lg border border-yellow-200">
                    <p className="text-sm text-yellow-600 font-medium">Pending Review</p>
                    <p className="text-2xl font-bold">{kpis.pending_review}</p>
                </div>
                <div className="bg-white p-4 shadow rounded-lg border border-green-200">
                    <p className="text-sm text-green-600 font-medium">Closed Today</p>
                    <p className="text-2xl font-bold">{kpis.closed_today}</p>
                </div>
            </div>

            {/* Table */}
            <div className="bg-white shadow rounded-lg overflow-hidden">
                <div className="flex justify-between items-center p-4 border-b border-gray-200 bg-gray-50">
                    <span className="font-semibold text-gray-700">{alerts.length} alerts</span>
                    <span className="text-sm text-green-600 font-semibold flex items-center">
                        <span className="w-2 h-2 rounded-full bg-green-500 mr-2 animate-pulse"></span>
                        Real-time active
                    </span>
                </div>
                <table className="min-w-full text-sm text-left">
                    <thead className="bg-gray-100 text-gray-600 uppercase text-xs">
                        <tr>
                            <th className="px-6 py-3 font-semibold">Alert ID</th>
                            <th className="px-6 py-3 font-semibold">Customer</th>
                            <th className="px-6 py-3 font-semibold">Alert Type</th>
                            <th className="px-6 py-3 font-semibold">Amount</th>
                            <th className="px-6 py-3 font-semibold">Risk Score</th>
                            <th className="px-6 py-3 font-semibold">Status</th>
                            <th className="px-6 py-3 font-semibold">Last Updated</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-200">
                        {alerts.map(alert => (
                            <tr key={alert.alert_id} className="hover:bg-gray-50 transition-colors">
                                <td className="px-6 py-4 font-mono font-medium text-blue-600">{alert.alert_id}</td>
                                <td className="px-6 py-4">
                                    <div className="font-semibold">{alert.customer_name}</div>
                                    <div className="text-xs text-gray-500">{alert.customer_cif}</div>
                                </td>
                                <td className="px-6 py-4 font-medium">{alert.alert_type}</td>
                                <td className="px-6 py-4">₹{alert.amount.toLocaleString('en-IN')}</td>
                                <td className="px-6 py-4">
                                    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                                        alert.risk_level === 'High' ? 'bg-red-100 text-red-800' : 
                                        alert.risk_level === 'Med' ? 'bg-yellow-100 text-yellow-800' : 
                                        'bg-green-100 text-green-800'
                                    }`}>
                                        {alert.risk_score} - {alert.risk_level}
                                    </span>
                                </td>
                                <td className="px-6 py-4">
                                    <span className={`inline-flex items-center px-2 py-0.5 border rounded-md text-xs font-medium ${
                                        alert.status === 'Open' ? 'border-red-200 text-red-700 bg-red-50' :
                                        alert.status === 'Closed' ? 'border-green-200 text-green-700 bg-green-50' :
                                        'border-yellow-200 text-yellow-700 bg-yellow-50'
                                    }`}>
                                        {alert.status}
                                    </span>
                                </td>
                                <td className="px-6 py-4 text-gray-500 text-xs">{alert.last_updated}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}