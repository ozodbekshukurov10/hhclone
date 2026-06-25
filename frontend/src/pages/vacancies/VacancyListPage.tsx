import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';

const mock = [
  { id: 1, title: 'Python Dasturchi', company: { name: 'TechCorp' }, salary_from: '5000000', salary_to: '10000000', currency: 'UZS', location: 'Toshkent', employment_type: "To'liq stavka" },
  { id: 2, title: 'Frontend Developer', company: { name: 'WebStudio' }, salary_from: '4000000', salary_to: '8000000', currency: 'UZS', location: 'Samarqand', employment_type: 'Masofaviy' },
  { id: 3, title: 'UX/UI Dizayner', company: { name: 'CreativeLab' }, salary_from: '6000000', salary_to: '12000000', currency: 'UZS', location: 'Toshkent', employment_type: "To'liq stavka" },
];

export default function VacancyListPage() {
  const { t } = useTranslation();
  const [list, setList] = useState<any[]>([]);

  useEffect(() => { setList(mock); }, []);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">{t('nav.vacancies')}</h1>
      <div className="space-y-3">
        {list.map(v => (
          <div key={v.id} className="card p-5 flex items-center gap-4">
            <div className="w-12 h-12 bg-yellow-100 rounded-xl flex items-center justify-center text-yellow-700 font-bold text-lg">{v.company?.name[0]}</div>
            <div className="flex-1">
              <h3 className="font-semibold text-lg text-gray-900">{v.title}</h3>
              <p className="text-gray-500 text-sm">{v.company?.name}</p>
            </div>
            <div className="text-right">
              <p className="text-yellow-700 font-semibold">{v.salary_from} - {v.salary_to} {v.currency}</p>
              <p className="text-gray-400 text-sm">{v.location} • {v.employment_type}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
