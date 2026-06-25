import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';

export default function LoginPage() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const [phone, setPhone] = useState('');
  const [code, setCode] = useState('');
  const [step, setStep] = useState<'phone' | 'code'>('phone');

  const handleSendCode = () => { if (phone.length >= 9) setStep('code'); };
  const handleVerify = () => {
    localStorage.setItem('access_token', 'test-token');
    navigate('/');
  };

  return (
    <div className="max-w-md mx-auto mt-20">
      <div className="card p-8">
        <h2 className="text-2xl font-bold text-center mb-6">{t('auth.login_title')}</h2>
        {step === 'phone' ? (
          <div className="space-y-4">
            <input type="tel" placeholder="+998 XX XXX XX XX" value={phone}
              onChange={e => setPhone(e.target.value)}
              className="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:ring-2 focus:ring-yellow-400" />
            <button onClick={handleSendCode} disabled={phone.length < 9}
              className="btn-primary w-full disabled:opacity-50">{t('auth.send_code')}</button>
          </div>
        ) : (
          <div className="space-y-4">
            <p className="text-sm text-gray-500 text-center">SMS kod {phone} raqamiga yuborildi</p>
            <input type="text" placeholder="000000" value={code} maxLength={6}
              onChange={e => setCode(e.target.value)}
              className="w-full px-4 py-3 rounded-lg border border-gray-200 text-center text-2xl tracking-widest focus:outline-none focus:ring-2 focus:ring-yellow-400" />
            <button onClick={handleVerify} disabled={code.length < 4}
              className="btn-primary w-full disabled:opacity-50">{t('common.confirm')}</button>
            <button onClick={() => setStep('phone')}
              className="text-sm text-yellow-600 hover:underline w-full">{t('auth.phone')} o'zgartirish</button>
          </div>
        )}
      </div>
    </div>
  );
}
