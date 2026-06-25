import { useTranslation } from 'react-i18next';

export default function HomePage() {
  const { t } = useTranslation();
  return (
    <div>
      <div className="glass rounded-2xl p-12 text-center mb-10">
        <h1 className="text-5xl font-bold text-gray-900 mb-4">{t('home.title')}</h1>
        <p className="text-xl text-gray-600 mb-8">{t('home.subtitle')}</p>
        <div className="max-w-2xl mx-auto flex gap-2">
          <input type="text" placeholder={t('home.search')}
            className="flex-1 px-6 py-4 rounded-xl border border-gray-200 focus:outline-none focus:ring-2 focus:ring-yellow-400 text-lg" />
          <button className="btn-primary px-8 text-lg">Qidirish</button>
        </div>
      </div>
      <section className="mb-12">
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-2xl font-bold text-gray-900">{t('home.recent')}</h2>
          <span className="text-yellow-600 cursor-pointer hover:underline">{t('home.all')}</span>
        </div>
        <div className="grid md:grid-cols-3 gap-4">
          {[1, 2, 3].map(i => (
            <div key={i} className="card p-6 cursor-pointer">
              <div className="flex items-center gap-3 mb-3">
                <div className="w-10 h-10 bg-yellow-100 rounded-lg flex items-center justify-center text-yellow-700 font-bold">C</div>
                <div>
                  <p className="font-semibold text-gray-900">Dasturchi</p>
                  <p className="text-sm text-gray-500">Kompaniya nomi</p>
                </div>
              </div>
              <p className="text-yellow-700 font-semibold">5 000 000 - 10 000 000 UZS</p>
              <p className="text-sm text-gray-500 mt-2">Toshkent • To'liq stavka</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
