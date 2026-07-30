import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { Account } from './account';
import { Observable } from 'rxjs';

@Service()
export class AccountsApi {
  private readonly http = inject(HttpClient);
  private readonly url = "/api/accounts"

  getAll(): Observable<Account[]> {
    return this.http.get<Account[]>(this.url)
  }
}
