import { useEffect, useState } from 'react';
import axios from 'axios';

interface Alert {
    id: string;
    transaction_id: string;
    rule_code: string;
    status: string;
}

export default function AlertDashboard() {
    const [alerts, setAlerts] = useState<Alert[]>([]);

    useEffect(() => {
        axios.get('http://localhost:8000/api/alerts')
             .then(res => setAlerts(res.data))
             .catch(err => console.error(err));
    }, []);

    return (
        <div className="p-8">
            <h1 className="text-2xl font-bold mb-4">STR Alert Dashboard</h1>
            <div className="bg-white shadow rounded-lg p-4">
                <table className="min-w-full">
                    <thead>
                        <tr>
                            <th className="px-4 py-2">Alert ID</th>
                            <th className="px-4 py-2">Transaction ID</th>
                            <th className="px-4 py-2">Rule Code</th>
                            <th className="px-4 py-2">Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {alerts.map(alert => (
                            <tr key={alert.id} className="border-t">
                                <td className="px-4 py-2">{alert.id}</td>
                                <td className="px-4 py-2">{alert.transaction_id}</td>
                                <td className="px-4 py-2 font-semibold text-red-600">{alert.rule_code}</td>
                                <td className="px-4 py-2">{alert.status}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}