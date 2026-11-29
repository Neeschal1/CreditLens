import React, { useState } from 'react';

interface BorrowerInput {
  age: number;
  monthly_income: number;
  loan_amount: number;
  existing_debt: number;
  employment_years: number;
  credit_history: 'Good' | 'Fair' | 'Bad';
  loan_duration: number;
}

interface FormFields {
  age: string;
  monthly_income: string;
  loan_amount: string;
  existing_debt: string;
  employment_years: string;
  credit_history: string;
  loan_duration: string;
}

const BorrowerForm: React.FC = () => {
  const [fields, setFields] = useState<FormFields>({
    age: '',
    monthly_income: '',
    loan_amount: '',
    existing_debt: '',
    employment_years: '',
    credit_history: 'Good',
    loan_duration: '',
  });
  const [submitted, setSubmitted] = useState<boolean>(false);
  const [result, setResult] = useState<RiskResult | null>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFields({ ...fields, [name]: value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const response = await fetch('http://127.0.0.1:8000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          age: parseInt(fields.age) || 0,
          monthly_income: parseInt(fields.monthly_income) || 0,
          loan_amount: parseInt(fields.loan_amount) || 0,
          existing_debt: parseInt(fields.existing_debt) || 0,
          employment_years: parseFloat(fields.employment_years) || 0,
          credit_history: fields.credit_history as string,
          loan_duration: parseInt(fields.loan_duration) || 12,
        }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Error from server');
      setResult(data);
      setSubmitted(true);
    } catch (err) {
      console.error('Error:', err);
      alert('Error connecting to backend. Make sure the FastAPI server is running.');
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6">
      {submitted && result ? (
        <div className="bg-white p-6 rounded-lg shadow-md mt-8">
          <h2 className="text-2xl font-bold mb-4">Credit Risk Assessment</h2>
          <p className="text-lg mb-4">
            Default Probability: <strong>{result.default_probability.toFixed(2)}</strong>
          </p>
          <p className="text-xl font-medium mb-4">
            Risk Classification: <span 
              className={result.risk_classification === 'Low' ? 'text-green-600' 
                : result.risk_classification === 'Medium' ? 'text-yellow-600' 
                : 'text-red-600'}>
              {result.risk_classification}
            </span>
          </p>
          <p className="text-sm mb-6">{result.explanation}</p>
          <h3 className="font-bold mb-3">Contributing Factors:</h3>
          <ul className="list-disc list-inside space-y-1 text-sm">
            {result.contributing_factors.map((factor, i) => (
              <li key={i}>{factor}</li>
            ))}
          </ul>
          <button 
            onClick={() => setResult(null)}
            className="mt-4 py-2 px-4 bg-blue-600 text-white rounded hover:bg-blue-700">
            Assess Another Borrower
          </button>
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="space-y-4">
          <h2 className="text-2xl font-bold">CreditLens - Credit Risk Assessment</h2>
          
          <div>
            <label className="block text-sm font-medium mb-1">Age</label>
            <input 
              type="number" 
              name="age" 
              placeholder="e.g., 35"
              value={fields.age}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Monthly Income (NPR)</label>
            <input 
              type="number" 
              name="monthly_income" 
              placeholder="e.g., 65000"
              value={fields.monthly_income}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Loan Amount Requested (NPR)</label>
            <input 
              type="number" 
              name="loan_amount" 
              placeholder="e.g., 500000"
              value={fields.loan_amount}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Existing Debt (NPR)</label>
            <input 
              type="number" 
              name="existing_debt" 
              placeholder="e.g., 150000"
              value={fields.existing_debt}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Employment Years</label>
            <input 
              type="number" 
              name="employment_years" 
              placeholder="e.g., 3"
              value={fields.employment_years}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Credit History</label>
            <select 
              name="credit_history"
              value={fields.credit_history}
              onChange={(e) => setFields({ ...fields, credit_history: e.target.value as 'Good' | 'Fair' | 'Bad' })}
              required
              className="w-full p-2 border rounded"
            >
              <option value="Good">Good</option>
              <option value="Fair">Fair</option>
              <option value="Bad">Bad</option>
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Loan Duration (months)</label>
            <input 
              type="number" 
              name="loan_duration" 
              placeholder="e.g., 24"
              value={fields.loan_duration}
              onChange={handleChange}
              required
              className="w-full p-2 border rounded"
            />
          </div>
          
          <button 
            type="submit" 
            className="py-2 px-4 bg-green-600 text-white rounded hover:bg-green-700"
          >
            Assess Credit Risk
          </button>
        </form>
      )}
    </div>
  );
};

interface RiskResult {
  default_probability: number;
  risk_classification: string;
  contributing_factors: string[];
  explanation: string;
}

export default BorrowerForm;