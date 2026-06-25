import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';

export default function RegisterPage() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const [step, setStep] = useState<'phone' | 'code' | 'info'>('phone');
  const [phone, setPhone] = useState('');
  const [code, setCode] = useState('');
  const [form, setForm] = useState({ full_name: '', role: 'seeker' });

  return (
    <div className="max-w-md mx-auto mt-20">
      <div className="card p-8">
        <h2 className="text-2xl font-bold text-center mb-6">{t('auth.register_title')}</h2>
        {step === 'phone' && (
          <div className="space-y-4">
            <input type="tel" placeholder="+998 XX XXX XX XX" value={phone}
              onChange={e => setPhone(e.target.value)}
              className="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:ring-2 focus:ring-yellow-400" />
            <button onClick={() => setStep('code')} disabled={phone.length < 9}
              className="btn-primary w-full disabled:opacity-50">{t('auth.send_code')}</button>
          </div>
        )}
        {step === 'code' && (
          <div className="space-y-4">
            <p className="text-sm text-gray-500 text-center">SMS kod yuborildi: {phone}</p>
            <input type="text" placeholder="000000" value={code} maxLength={6}
              onChange={e => setCode(e.target.value)}
              className="w-full px-4 py-3 rounded-lg border border-gray-200 text-center text-2xl tracking-widest focus:outline-none focus:ring-2 focus:ring-yellow-400" />
            <button onClick={() => setStep('info')} disabled={code.length < 4}
              className="btn-primary w-full disabled:opacity-50">{t('common.confirm')}</button>
          </div>
        )}
        {step === 'info' && (
          <div className="space-y-4">
            <input type="text" placeholder={t('auth.full_name')} value={form.full_name}
              onChange={e => setForm({ ...form, full_name: e.target.value })}
              className="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:ring-2 focus:ring-yellow-400" />
            <div className="flex gap-3">
              <button onClick={() => setForm({ ...form, role: 'seeker' })}
                className={`flex-1 py-3 rounded-lg border-2 ${form.role === 'seeker' ? 'border-yellow-400 bg-yellow-50' : 'border-gray-200'}`}>
                {t('auth.role_seeker')}
              </button>
              <button onClick={() => setForm({ ...form, role: 'employer' })}
                className={`flex-1 py-3 rounded-lg border-2 ${form.role === 'employer' ? 'border-yellow-400 bg-yellow-50' : 'border-gray-200'}`}>
                {t('auth.role_employer')}
              </button>
            </div>
            <button onClick={() => { localStorage.setItem('access_token', 'test-token'); navigate('/'); }}
              disabled={!form.full_name}
              className="btn-primary w-full disabled:opacity-50">{t('common.confirm')}</button>
          </div>
        )}
      </div>
    </div>
  );
}
