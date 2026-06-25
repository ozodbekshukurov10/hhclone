import { Link, Outlet, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';

const langs = [
  { code: 'uz', label: "O'zbek" },
  { code: 'ru', label: 'Русский' },
  { code: 'en', label: 'English' },
];

export default function Layout() {
  const { t, i18n } = useTranslation();
  const navigate = useNavigate();
  const token = localStorage.getItem('access_token');

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="glass sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 py-3 flex items-center justify-between">
          <Link to="/" className="text-2xl font-bold text-gray-900">
            HH<span className="text-yellow-500">.Clone</span>
          </Link>
          <nav className="hidden md:flex items-center gap-6 text-gray-700">
            <Link to="/" className="hover:text-yellow-600">{t('nav.home')}</Link>
            <Link to="/vacancies" className="hover:text-yellow-600">{t('nav.vacancies')}</Link>
          </nav>
          <div className="flex items-center gap-3">
            <select value={i18n.language} onChange={(e) => { i18n.changeLanguage(e.target.value); localStorage.setItem('lang', e.target.value); }}
              className="bg-transparent border border-gray-300 rounded px-2 py-1 text-sm">
              {langs.map(l => <option key={l.code} value={l.code}>{l.label}</option>)}
            </select>
            {token ? (
              <button onClick={() => { localStorage.clear(); navigate('/login'); }}
                className="text-sm text-gray-600 hover:text-red-600">{t('nav.logout')}</button>
            ) : (
              <>
                <Link to="/login" className="text-sm text-gray-700 hover:text-yellow-600">{t('nav.login')}</Link>
                <Link to="/register" className="btn-primary text-sm">{t('nav.register')}</Link>
              </>
            )}
          </div>
        </div>
      </header>
      <main className="max-w-7xl mx-auto px-4 py-6">
        <Outlet />
      </main>
    </div>
  );
}
